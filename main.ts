// news-image-20261129: one image summing up Sunday 29 November 2026.
// The picture itself is drawn by build_image.py (PIL, flat vector shapes,
// DejaVu text, no photographs or downloads) and shipped as entry.png.
// This program only verifies the picture against the gate's limits and
// places an identical copy at /output/entry.png. Node 22, stdlib only.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const TARGET = join(OUT_DIR, "entry.png");

// Gate limits from the competition rules: whole PNG or JPEG, at most
// 1 MiB and at most 1024 by 1024 pixels.
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

// Read the PNG magic (8 bytes) and the IHDR width/height (bytes 16-23,
// big-endian) so we can refuse a picture past the gate before copying it.
function pictureSize(buf: Buffer): { width: number; height: number } {
  const magic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 24 || !buf.subarray(0, 8).equals(magic)) {
    throw new Error("entry.png is not a PNG file");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk where the gate expects it");
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function checkPicture(buf: Buffer): string[] {
  const problems: string[] = [];
  if (buf.length > MAX_BYTES) {
    problems.push(`entry.png is ${buf.length} bytes, over the ${MAX_BYTES} limit`);
  }
  const { width, height } = pictureSize(buf);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`entry.png is ${width}x${height}, over the ${MAX_SIDE}x${MAX_SIDE} limit`);
  }
  return problems;
}

// Copying bytes is deterministic: both grader runs write the same file.
const picture = readFileSync(SOURCE);
for (const problem of checkPicture(picture)) {
  console.error(problem);
  process.exit(1);
}
mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);
const written = statSync(TARGET);
console.log(`wrote ${TARGET} (${written.size} bytes, ${pictureSize(picture).width}x${pictureSize(picture).height})`);
