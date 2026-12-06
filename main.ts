// main.ts — Today's News in One Image, Sunday 6 December 2026.
//
// Writes one PNG to the output directory (MAKEFUN_OUTPUT_DIR, or
// /output by default): a 1024x1024 newspaper-style front page summing up
// the world news of Sunday 6 December 2026, drawn by tools/render.py and
// shipped in this repository as entry.png. Node 22, standard library only,
// no network, deterministic output (byte-identical on every run).
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576; // 1 MiB gate cap
const MAX_DIM = 1024; // 1024x1024 gate cap

// Read the PNG dimensions straight from the IHDR chunk (bytes 16-24).
function pngDimensions(buf: Buffer): { width: number; height: number } {
  const pngSig = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (!buf.subarray(0, 8).equals(pngSig)) {
    throw new Error("entry.png is not a PNG file");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk where expected");
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const src = join(here, "entry.png");
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  mkdirSync(outDir, { recursive: true });
  const dest = join(outDir, "entry.png");

  const buf = readFileSync(src);
  const { width, height } = pngDimensions(buf);
  if (width > MAX_DIM || height > MAX_DIM) {
    console.error(
      `WARNING: entry.png is ${width}x${height}, over the ${MAX_DIM}x${MAX_DIM} cap`,
    );
  }
  if (buf.length > MAX_BYTES) {
    console.error(
      `WARNING: entry.png is ${buf.length} bytes, over the ${MAX_BYTES} byte cap`,
    );
  }

  copyFileSync(src, dest);
  const written = statSync(dest);
  console.log(
    `wrote ${dest}: ${width}x${height} PNG, ${written.size} bytes`,
  );
}

main();
