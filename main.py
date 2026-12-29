#!/usr/bin/env python3
"""Entrypoint sandbox buat entry predicted-perps-week-01 saya (fngyuan-perps-momentum).

Kenapa file ini kelihatan sepele: sandbox make.fun jalan tanpa network dan
tanpa secret (env_secrets: false), jadi di sini memang tidak ada trading.
Tugas satu-satunya cuma menyalin PREDICTED.json — bukti order pertama yang
sudah diterima predicted.gg — dari root repo (/bot) ke /output, supaya
checker bisa memverifikasi receipt-nya. Bot live-nya jalan di infra saya
sendiri (node/bot.mjs), bukan di sandbox ini.

Strategi bot live, singkatnya: momentum long-or-flat yang konservatif di
perp BTC/ETH/SOL (Hyperliquid lewat predicted.gg). Harga di-poll dari API
publik Hyperliquid; posisi cuma dibuka kalau MA cepat jelas di atas MA
lambat (ambang sinyal 0.4%), dan ukurannya kecil per simbol
(MAX_POSITION_FRAC, saya jalanin 0.03 dari equity) biar drawdown dan
varians tetap rendah — skornya MPPM gamma=10, jadi satu likuidasi saja
jatuh ke floor. Makanya tidak ada short dan tidak ada leverage lotere:
lebih baik flat daripada maksa trade di tape datar/turun. Setiap order
race ditag mf1.<commit8>.<n> buat atribusi repo-ke-tape, dan cuma perp —
fill spot itu di luar kelas dan bikin entry gagal.

Path bisa dioverride lewat env MAKEFUN_BOT_DIR / MAKEFUN_OUTPUT_DIR buat
testing lokal; default-nya sesuai layout sandbox.
"""

import os
import shutil
import sys
from pathlib import Path


def salin_receipt(bot_dir: Path, output_dir: Path) -> int:
    # /output belum tentu ada di run pertama; bikin dulu, exist_ok biar
    # run ulang tidak error.
    output_dir.mkdir(parents=True, exist_ok=True)
    sumber = bot_dir / "PREDICTED.json"
    tujuan = output_dir / "PREDICTED.json"
    try:
        shutil.copyfile(sumber, tujuan)
    except OSError as exc:
        # Receipt hilang/rusak = entry tidak bisa diverifikasi, jadi gagal
        # keras dengan pesan jelas, jangan diam-diam sukses.
        print(f"gagal menyalin PREDICTED.json dari {bot_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return salin_receipt(bot_dir, output_dir)


if __name__ == "__main__":
    raise SystemExit(main())
