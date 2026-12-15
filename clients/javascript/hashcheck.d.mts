export type Code = 0 | 1 | 2 | 3;
export declare const sources: readonly [
  "not_found", "service_listed", "validator_submitted", "user_reported",
];
export declare function hashFile(path: string): Promise<string>;

export declare class HashCheck {
  constructor(testPort?: string);
  checkHashes(hashes: readonly string[]): Promise<Record<string, Code>>;
  checkFile(path: string): Promise<Code>;
  checkDirectory(directory: string): Promise<Record<string, Code>>;
}
