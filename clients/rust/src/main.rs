use std::{collections::BTreeMap, env, path::Path, process::ExitCode};
use xexle_hashcheck::{Client, Result};

fn run(args: &[String]) -> Result<BTreeMap<String, u8>> {
    let test_port = match env::var("HASHCHECK_TEST_PORT") {
        Err(env::VarError::NotPresent) => None,
        Ok(raw) if raw.bytes().all(|b| b.is_ascii_digit()) => Some(raw.parse()?),
        _ => return Err("invalid HASHCHECK_TEST_PORT".into()),
    };
    let client = Client { test_port };
    match args {
        [mode, hashes @ ..] if mode == "hash" => client.check_hashes(hashes),
        [mode, path] if mode == "file" => {
            let code = client.check_file(Path::new(path))?;
            Ok(BTreeMap::from([(path.clone(), code)]))
        }
        [mode, path] if mode == "dir" => client.check_directory(Path::new(path)),
        _ => Err("usage: hashcheck hash HASH [HASH ...] | file PATH | dir PATH".into()),
    }
}

fn main() -> ExitCode {
    match run(&env::args().skip(1).collect::<Vec<_>>()) {
        Ok(result) => {
            println!("{}", serde_json::json!(result));
            ExitCode::SUCCESS
        }
        Err(err) => {
            eprintln!("{err}");
            ExitCode::FAILURE
        }
    }
}
