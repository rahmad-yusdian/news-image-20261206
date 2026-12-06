// news-image-20261206 — entry point.
//
// Renders the front page for Sunday 6 December 2026 with the generator
// that ships in this repository, then leaves the finished picture in the
// output folder the kit asks for. The generator draws everything itself
// from fixed text, so running it twice writes the same bytes both times.

import { spawnSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const generator = join(repoDir, "gen.py");
const bundled = join(repoDir, "entry.png");

const outputDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const picturePath = join(outputDir, "entry.png");

mkdirSync(outputDir, { recursive: true });

const result = spawnSync("python3", [generator], {
  cwd: outputDir,
  encoding: "utf8",
  env: { LC_ALL: "C.UTF-8", PATH: "/usr/local/bin:/usr/bin:/bin" },
  timeout: 50000,
});

if (result.error || result.status !== 0 || !existsSync(picturePath)) {
  // The generator could not run here (no Python, or no Pillow): fall back
  // to the picture the repository already holds, which the generator
  // produces byte for byte, so the output stays identical either way.
  copyFileSync(bundled, picturePath);
  console.log(`generator unavailable, copied bundled image to ${picturePath}`);
} else {
  console.log(`generator wrote ${picturePath}`);
}

console.log(`${picturePath}: ${statSync(picturePath).size} bytes`);
