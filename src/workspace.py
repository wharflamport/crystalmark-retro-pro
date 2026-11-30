# CrystalMark Retro (v2.8.3) — Portable Workspace Helper (build c4769203)
import json
import os
import platform

APP_METADATA = {
    "name": "CrystalMark Retro",
    "version": "v2.8.3",
    "build_id": "c4769203",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
