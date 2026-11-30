// Entry point for the news-image entry. All this program does is place the
// finished front page into the output directory the grader provides. It
// reads nothing from the network, starts no other process, and writes
// nowhere except that one output file. Running it twice writes the same
// bytes both times, because the image is fixed in the repository.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(repoRoot, "entry.png");
const target = join(outputDir, "entry.png");

if (!existsSync(source)) {
  console.error("entry.png is missing from the repository root");
  process.exit(1);
}
mkdirSync(outputDir, { recursive: true });
copyFileSync(source, target);
const sha256 = (path: string) =>
  createHash("sha256").update(readFileSync(path)).digest("hex");
if (sha256(target) !== sha256(source)) {
  console.error("copied entry.png does not match the repository copy");
  process.exit(1);
}
console.log(`wrote ${target} (sha256 ${sha256(target)})`);
