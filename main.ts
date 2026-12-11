// main.ts — entrypoint for "One Image: The Fridge at 3 A.M."
// Writes the entry image to the grader's output directory as entry.png.
// The picture is drawn deterministically by draw.py (PIL vector
// illustration); this file performs a verified copy only.
// Node and Bun compatible: node: builtins only.
import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);

// Gate: a whole PNG, at most 1 MiB, exactly 1024 by 1024.
if (buf.length === 0) {
  throw new Error("entry.png is empty");
}
if (buf.length > 1024 * 1024) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB limit`);
}
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < pngMagic.length; i++) {
  if (buf[i] !== pngMagic[i]) {
    throw new Error("entry.png is not a PNG");
  }
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}

const hash = createHash("sha256").update(buf).digest("hex");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

const written = statSync(dst);
console.log(`entry.png -> ${dst} (${written.size} bytes, sha256 ${hash})`);
