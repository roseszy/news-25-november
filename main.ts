// Entry program for the make.fun "Sum up 25 November's world news in one
// image" bounty (news-image-20261125).
//
// The image itself is the entry: entry.png in this repository is a
// hand-drawn (PIL) infographic of the day's six biggest verified stories.
// This program only copies it to the output directory, so both graded runs
// write byte-identical output. Node 22, standard library only, no network.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const src = join(repoRoot, "entry.png");
const dst = join(outDir, "entry.png");
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
// Fail loudly if the copy is ever incomplete, so a bad run can never
// silently pass as a valid entry.
if (statSync(src).size !== statSync(dst).size) {
  throw new Error("entry.png copy size mismatch");
}
console.log("wrote entry.png to", outDir);
