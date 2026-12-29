// Sandbox entrypoint for predicted-perps-week-01 (program/v1, Node 22, standard library only).
// Copies PREDICTED.json from the repository root (/bot) to /output/PREDICTED.json.
// Live trading runs on your own infrastructure using node/bot.mjs or python/main.py;
// this sandbox runs with no network and env_secrets: false, so no keys are read here.
//
// Strategy (live bot, node/bot.mjs): conservative long-or-flat momentum on
// BTC/ETH/SOL perpetuals (Hyperliquid symbols on predicted.gg). Prices are
// polled from Hyperliquid's public API; a position is only opened when the
// fast moving average sits clearly above the slow one (signal threshold
// 0.4%), sized at a small fraction of equity per symbol (MAX_POSITION_FRAC,
// run at 0.03) to keep drawdown and variance low for MPPM(gamma=10).
// No shorts, no leverage lottery: one liquidation scores at the floor, so
// the bot prefers staying flat over forcing trades in a flat/down tape.
// Every race order is tagged mf1.<commit8>.<n> for repo-to-tape attribution,
// perpetuals only (a spot fill would be out of class and fail the entry).
//
// Revision note (29 Dec): main.py was still the untouched kit starter, so
// the Python entrypoint now carries the same strategy write-up as this
// file. Parameters I settled on after the first live hours: poll every
// 60s (faster polling just churns fees on a 0.4% threshold), keep
// MAX_POSITION_FRAC at 0.03 so all three symbols long at once is still
// under 10% of equity, and never average down — if the fast MA rolls
// back under the slow MA the position closes instead of being defended.
// The sandbox copy below stays deliberately boring: no network, no keys,
// just the PREDICTED.json receipt into /output for the checker.

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(join(BOT_DIR, 'PREDICTED.json'), join(OUTPUT_DIR, 'PREDICTED.json'));
} catch (err) {
  console.error(`PREDICTED.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
