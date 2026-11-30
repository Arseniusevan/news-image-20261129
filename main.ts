// Entry point for the news-image entry. The finished front page lives in
// this repository as entry.png; this program's only job is to place a copy
// of it in the output directory the grader provides, and to refuse to
// finish unless the copy is byte for byte the same. It uses the Node
// standard library only: no network, no child processes, no writes
// anywhere else. Two runs write the same bytes because the image is fixed.
import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

function digest(path: string): string {
  return createHash("sha256").update(readFileSync(path)).digest("hex");
}

function fail(message: string): never {
  console.error(message);
  process.exit(1);
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const from = join(here, "entry.png");
  const to = join(outDir, "entry.png");

  if (!existsSync(from)) {
    fail("entry.png is missing from the repository root");
  }
  mkdirSync(outDir, { recursive: true });
  copyFileSync(from, to);
  if (digest(to) !== digest(from)) {
    fail("copied entry.png does not match the repository copy");
  }
  console.log(`wrote ${to} (sha256 ${digest(to)})`);
}

main();
