//! SHA-256 lookups with Xexle HashCheck.
use serde_json::Value;
use sha2::{Digest, Sha256};
use std::{
    collections::{BTreeMap, HashSet},
    fs, io,
    num::NonZeroU16,
    path::Path,
    thread,
    time::Duration,
};

pub type Result<T> = std::result::Result<T, Box<dyn std::error::Error + Send + Sync>>;

/// Stream a regular file locally. No request is made.
pub fn hash_file(path: &Path) -> Result<String> {
    if !path.symlink_metadata()?.is_file() {
        return Err("expected a regular file".into());
    }
    let mut hash = Sha256::new();
    io::copy(&mut fs::File::open(path)?, &mut hash)?;
    Ok(format!("{:x}", hash.finalize()))
}

pub fn source(code: u8) -> &'static str {
    match code {
        0 => "not_found",
        1 => "service_listed",
        2 => "validator_submitted",
        3 => "user_reported",
        _ => "unknown",
    }
}

/// Defaults to the public service. A test port selects a local mock server.
#[derive(Default)]
pub struct Client {
    pub test_port: Option<NonZeroU16>,
}

impl Client {
    /// Check one or more SHA-256 digests. The keys are lowercase, deduplicated digests.
    pub fn check_hashes(&self, hashes: &[impl AsRef<str>]) -> Result<BTreeMap<String, u8>> {
        let mut seen = HashSet::new();
        let mut unique = Vec::new();
        for value in hashes {
            let hash = value.as_ref();
            if hash.len() != 64 || !hash.bytes().all(|b| b.is_ascii_hexdigit()) {
                return Err("invalid SHA-256 digest".into());
            }
            let hash = hash.to_ascii_lowercase();
            if seen.insert(hash.clone()) {
                unique.push(hash);
            }
        }
        if unique.is_empty() {
            return Err("expected at least one SHA-256 digest".into());
        }

        let mut config = ureq::Agent::config_builder()
            .max_redirects(0)
            .timeout_global(Some(Duration::from_secs(30)));
        let url = if let Some(port) = self.test_port {
            config = config.proxy(None);
            format!("http://127.0.0.1:{port}/api/check")
        } else {
            "https://hashcheck.xexle.com/api/check".to_owned()
        };
        let client = config.build().new_agent();
        let mut codes = BTreeMap::new();
        for (i, batch) in unique.chunks(100).enumerate() {
            if i > 0 {
                thread::sleep(Duration::from_secs(10));
            }
            let mut response = client.post(&url).send_form([
                ("hashes", batch.join(",").as_str()),
                ("include_missing", "1"),
            ])?;
            if !response.status().is_success() {
                return Err(format!("HashCheck HTTP {}", response.status()).into());
            }
            let body = response
                .body_mut()
                .with_config()
                .limit(1 << 20)
                .read_to_vec()?;
            let reply: Value = serde_json::from_slice(&body)?;
            if !reply["message"].is_null() && reply["message"] != "" {
                return Err(format!("HashCheck: {}", reply["message"]).into());
            }
            let data = reply["data"].as_object().ok_or("invalid HashCheck data")?;
            if reply["status"] != true || data.len() != batch.len() {
                return Err("incomplete or rejected HashCheck request".into());
            }
            for hash in batch {
                let code = data
                    .get(hash)
                    .and_then(Value::as_u64)
                    .filter(|code| *code <= 3)
                    .ok_or("missing or invalid HashCheck code")?;
                codes.insert(hash.clone(), code as u8);
            }
        }
        Ok(codes)
    }

    /// Compute a local SHA-256 digest and check it.
    pub fn check_file(&self, path: &Path) -> Result<u8> {
        let hash = hash_file(path)?;
        let codes = self.check_hashes(&[&hash])?;
        Ok(codes[&hash])
    }

    /// Recursively check regular files, skipping symlinks. Paths stay local.
    pub fn check_directory(&self, root: &Path) -> Result<BTreeMap<String, u8>> {
        if !root.symlink_metadata()?.is_dir() {
            return Err("expected a directory".into());
        }
        let mut files = BTreeMap::new();
        collect_files(root, &mut files)?;
        if files.is_empty() {
            return Ok(BTreeMap::new());
        }
        let codes = self.check_hashes(&files.values().collect::<Vec<_>>())?;
        Ok(files
            .into_iter()
            .map(|(path, hash)| (path, codes[&hash]))
            .collect())
    }
}

fn collect_files(root: &Path, files: &mut BTreeMap<String, String>) -> Result<()> {
    for item in fs::read_dir(root)? {
        let item = item?;
        let path = item.path();
        let kind = item.file_type()?;
        if kind.is_dir() {
            collect_files(&path, files)?;
        } else if kind.is_file() {
            let key = path.to_str().ok_or("expected a UTF-8 path")?;
            files.insert(key.to_owned(), hash_file(&path)?);
        }
    }
    Ok(())
}
