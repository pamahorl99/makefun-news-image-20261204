// News-image entry for Friday 4 December 2026 (Node 22, standard library
// only): the image is the entry.png beside this file, drawn with PIL from
// the day's verified news, and this program copies it to /output/entry.png.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

// The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024
// pixels; entry.png is 1024x1024 and well under the cap, so the copy
// passes it as-is. The copy is byte-identical on every run.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
