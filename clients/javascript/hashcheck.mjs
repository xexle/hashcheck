import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { lstat, readdir } from "node:fs/promises";
import { join } from "node:path";
import { setTimeout as sleep } from "node:timers/promises";

export const sources = Object.freeze([
  "not_found", "service_listed", "validator_submitted", "user_reported",
]);

export async function hashFile(path) {
  if (!(await lstat(path)).isFile()) throw new Error("Expected a regular file");
  const digest = createHash("sha256");
  for await (const chunk of createReadStream(path)) digest.update(chunk);
  return digest.digest("hex");
}

async function* filesUnder(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const path = join(directory, entry.name);
    if (entry.isDirectory()) yield* filesUnder(path);
    else if (entry.isFile()) yield path;
  }
}

export class HashCheck {
  #url = "https://hashcheck.xexle.com/api/check";

  constructor(testPort) {
    if (testPort !== undefined) {
      if (!/^[1-9][0-9]{0,4}$/.test(testPort) || Number(testPort) > 65535) {
        throw new Error("Invalid test port");
      }
      this.#url = `http://127.0.0.1:${testPort}/api/check`;
    }
  }

  async checkHashes(hashes) {
    if (!Array.isArray(hashes) || !hashes.length) throw new Error("Expected at least one hash");
    const unique = new Set();
    for (const hash of hashes) {
      if (typeof hash !== "string" || !/^[0-9a-fA-F]{64}$/.test(hash)) {
        throw new Error("Expected a hexadecimal SHA-256 digest");
      }
      unique.add(hash.toLowerCase());
    }

    const keys = [...unique];
    const result = {};
    for (let i = 0; i < keys.length; i += 100) {
      if (i) await sleep(10_000);
      const batch = keys.slice(i, i + 100);
      const response = await fetch(this.#url, {
        method: "POST",
        body: new URLSearchParams({ hashes: batch.join(","), include_missing: "1" }),
        signal: AbortSignal.timeout(30_000),
        redirect: "error",
      });
      if (!response.ok) throw new Error(`HashCheck HTTP ${response.status}`);
      const reply = await response.json();
      if (reply?.status !== true || (reply.message !== undefined && reply.message !== "")) {
        throw new Error(reply?.message || "HashCheck lookup failed");
      }
      for (const hash of batch) {
        const code = reply.data?.[hash];
        if (!Number.isInteger(code) || code < 0 || code > 3) {
          throw new Error("Missing or invalid HashCheck result");
        }
        result[hash] = code;
      }
    }
    return result;
  }

  async checkFile(path) {
    const hash = await hashFile(path);
    return (await this.checkHashes([hash]))[hash];
  }

  async checkDirectory(directory) {
    if (!(await lstat(directory)).isDirectory()) throw new Error("Expected a directory");
    const files = new Map();
    for await (const path of filesUnder(directory)) files.set(path, await hashFile(path));
    if (!files.size) return {};
    const codes = await this.checkHashes([...files.values()]);
    return Object.fromEntries([...files].map(([path, hash]) => [path, codes[hash]]));
  }
}
