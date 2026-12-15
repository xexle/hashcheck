import { HashCheck } from "./hashcheck.mjs";

export async function run(Client) {
  const [mode, ...args] = process.argv.slice(2);
  try {
    const client = new Client(process.env.HASHCHECK_TEST_PORT);
    let result;
    if (mode === "hash" && args.length) result = await client.checkHashes(args);
    else if (mode === "file" && args.length === 1) result = { [args[0]]: await client.checkFile(args[0]) };
    else if (mode === "dir" && args.length === 1) result = await client.checkDirectory(args[0]);
    else throw new Error("Expected hash HEX [HEX ...] | file PATH | dir PATH");
    console.log(JSON.stringify(result));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}

if (import.meta.main) await run(HashCheck);
