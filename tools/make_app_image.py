"""Capture app_image.jpg from the promo face-scan page (needs Microsoft Edge)."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_APP = ROOT / "app_image.jpg"
OUT_NEHE = ROOT.parent / "nehe.me" / "generate-3d-face-mesh.jpg"
PORT = int(os.environ.get("MESH_PORT", "8788"))
URL = f"http://127.0.0.1:{PORT}/static/promo-capture.html"


def edge() -> str:
    for p in (
        shutil.which("msedge"),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if p and os.path.exists(p):
            return p
    raise SystemExit("Microsoft Edge not found (needed for --screenshot).")


def main() -> None:
    os.chdir(ROOT)
    # uvicorn directly, not run.py: run.py also opens a browser tab, which is left without a server once the capture is done
    srv = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", str(PORT)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(80):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORT}/", timeout=1)
                break
            except Exception:
                time.sleep(0.35)
        else:
            raise SystemExit("Could not reach mesh app")

        shot = ROOT / "tools" / "_promo_shot.png"
        shot.unlink(missing_ok=True)
        subprocess.run(
            [
                edge(),
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size=1120,820",
                "--virtual-time-budget=25000",
                f"--screenshot={shot}",
                URL,
            ],
            check=True,
            timeout=120,
        )
        if not shot.is_file():
            raise SystemExit("Screenshot missing")

        # PNG from Edge -> JPEG for site + README
        from PIL import Image

        im = Image.open(shot).convert("RGB")
        im.save(OUT_APP, "JPEG", quality=92, optimize=True)
        shutil.copy2(OUT_APP, OUT_NEHE)
        shot.unlink(missing_ok=True)
        print(f"Wrote {OUT_APP}")
        print(f"Wrote {OUT_NEHE}")
    finally:
        srv.terminate()
        try:
            srv.wait(timeout=5)
        except subprocess.TimeoutExpired:
            srv.kill()


if __name__ == "__main__":
    main()