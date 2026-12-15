import { HashCheck as Client, sources, type Code } from "../javascript/hashcheck.mjs";

export { hashFile, sources, type Code } from "../javascript/hashcheck.mjs";

export type FileResult = {
  path: string;
  code: Code;
  source: (typeof sources)[Code];
};

export class HashCheck extends Client {
  async inspectFile(path: string): Promise<FileResult> {
    const code = await this.checkFile(path);
    return { path, code, source: sources[code] };
  }
}
