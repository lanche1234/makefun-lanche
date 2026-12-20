// Writes the entry text for make.fun's "The Funniest Excuse for Missing a Meeting" bounty.
// The grader mounts a writable directory at /output; outside its container it names
// the same directory in MAKEFUN_OUTPUT_DIR.
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const line = "I'm sorry I missed the meeting — I was having a very convincing dream that I attended it.";

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.txt'), line, 'utf8');
