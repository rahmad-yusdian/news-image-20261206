// main.ts — news-image-20261206 entry
//
// Copies the newspaper front page image (entry.png, sitting next to this
// file) into the grading output directory as entry.png, after checking that
// it really is a PNG and warning when it breaks the competition's size
// guidance (at most 1 MiB, at most 1024 x 1024 pixels).
//
// Run it with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// With MAKEFUN_OUTPUT_DIR unset it writes to /output, which is where the
// grader expects the finished image.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

// The eight bytes every PNG file starts with.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

// Competition guidance for the finished image.
const MAX_BYTES = 1024 * 1024; // 1 MiB
const MAX_WIDTH = 1024;
const MAX_HEIGHT = 1024;

// A PNG header needs the 8-byte magic plus the 25-byte IHDR chunk
// (4 length + 4 type + 13 data + 4 CRC) before width/height can be read.
const MIN_HEADER_BYTES = 8 + 25;

// Where the source image lives: beside this file, whatever the working
// directory happens to be when the grader runs it.
const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = resolve(here, "entry.png");

// The grader mounts its output at /output; MAKEFUN_OUTPUT_DIR lets the
// same program be run locally into any folder instead.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR
  ? resolve(process.env.MAKEFUN_OUTPUT_DIR)
  : "/output";
const targetPath = join(outputDir, "entry.png");

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function main(): void {
  if (!existsSync(sourcePath)) {
    fail(`source image not found: ${sourcePath}`);
  }

  const bytes = readFileSync(sourcePath);

  if (bytes.length < MIN_HEADER_BYTES) {
    console.error(
      `warning: ${sourcePath} is only ${bytes.length} bytes, too short to hold a PNG header`,
    );
  }

  if (!bytes.subarray(0, PNG_MAGIC.length).equals(PNG_MAGIC)) {
    fail(`${sourcePath} does not start with the PNG magic bytes`);
  }

  // Width and height live in the IHDR chunk: bytes 16..19 and 20..23,
  // stored big-endian. Only read them when the header is long enough.
  if (bytes.length >= MIN_HEADER_BYTES) {
    const width = bytes.readUInt32BE(16);
    const height = bytes.readUInt32BE(20);

    if (width > MAX_WIDTH || height > MAX_HEIGHT) {
      console.error(
        `warning: image is ${width}x${height}, larger than the ${MAX_WIDTH}x${MAX_HEIGHT} limit the grader expects — it may be rejected`,
      );
    }
  }

  const size = statSync(sourcePath).size;
  if (size > MAX_BYTES) {
    console.error(
      `warning: image is ${size} bytes, over the ${MAX_BYTES}-byte guidance`,
    );
  }

  mkdirSync(outputDir, { recursive: true });
  copyFileSync(sourcePath, targetPath);

  console.log(`wrote ${targetPath} (${size} bytes)`);
}

main();
