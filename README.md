# Generate 3D Face Mesh

**Runs on Windows, Linux and macOS.** The release download is for Windows; on Linux and macOS, build from source with `build_linux.sh` or `build_mac.sh`. macOS is untested.

## Easy setup (from the source code)

Download the source (**Code**, then **Download ZIP**) and unzip it. Then:

- **Windows:** double-click `setup.bat`.
- **Linux and macOS:** run `sh setup.sh`.

A small window offers **Start app**, **Start web**, **Build single program**, **Add shortcuts** and **Install / repair**. It installs what is needed, and asks before installing Python or other tools.

**2026 Jeff Molofee (NeHe)**

A small local app that builds a 3D mesh of your face from your webcam, and exports it as an OBJ model. Everything runs on your machine: no cloud, no account, no internet needed.

<p align="center">
  <img src="app_image.jpg" alt="Generate 3D Face Mesh screenshot" width="100%">
</p>

## How it works

Look at the camera and move your head slowly around. The page tracks your face in the browser (MediaPipe, bundled) and keeps the best photo for each head angle. A grid shows which angles are covered, and a live mesh preview shows your face as it is mapped. When coverage is good, **Save** blends the photos into one seamless skin texture. **Export 3D model** then writes an OBJ model that uses it.

## Features

- Live face tracking with a pose-coverage grid
- Best photo kept for each head angle
- Live mesh preview with scan accuracy, skin-mapped and colour-consistency stats
- Seamless blended skin texture
- OBJ export (`mesh.obj`, `mesh.mtl`, `skin.png`)
- In-app 3D viewer
- Separate profile for each person

## Promo screenshot

`python tools/make_app_image.py` rebuilds `app_image.jpg` (and copies to `nehe.me/generate-3d-face-mesh.jpg`). Needs Microsoft Edge; uses a photoreal promo portrait and real MediaPipe tessellation on the live-mesh pane.

## What's New

### v2.0.1

- **Fixed:** when the scan cannot start, the message now says what failed instead of always blaming the camera.

### v2.0.0

- **Fixed:** the program no longer keeps running after its window or tab is closed.
- **Added:** build scripts for Linux and macOS (only Windows has been tested thoroughly).

## Running it

**Release (Windows):** download the zip from [Releases](../../releases), extract it and run `Generate 3D Face Mesh.exe`. No installation required.

**From source:** double-click `setup.bat` (Windows) or run `sh setup.sh` (Linux, macOS), then press **Start app** (own window) or **Start web** (browser tab). The first start installs the few packages in `requirements.txt` (needs Python 3.11+).

**Manual install (any platform):**
```bash
pip install -r requirements.txt
python run.py          # own window
python run.py web      # browser tab
```

The app listens on `http://localhost:8780`. It stops by itself a few seconds after you close its window (or its last browser tab).

## Where your scans go

Everything for a person goes in `output/<name>/` (next to the .exe when using the release). The folder is the lowercase name: Jeff Molofee → `jeff_molofee`. Saving a scan builds the whole `mesh/` folder automatically.

| File | Description |
|---|---|
| `profile.json` | the name as typed |
| `photos/` | the best photo for each pose, with `photos.json` (measured head angle for each) |
| `mesh/mesh.obj`, `mesh.mtl`, `skin.png` | the 3D model and its skin texture: everything a 3D tool needs |
| `mesh/mesh.json` | the same mesh as plain data, used by the in-app viewer |
| `mesh/skin_atlas.json`, `preview.jpg` | the layout the model is built from, and a small picture of the skin |

## Project Structure

| File | Description |
|---|---|
| `run.py` | starts the local server and opens the window |
| `app/` | the server: scan saving, skin blending and OBJ export |
| `static/` | the web page: scan screen, face tracking and 3D viewer (MediaPipe bundled) |
| `setup.bat` / `setup.sh` | setup menu: install, start, build, shortcuts |
| `requirements.txt` | Python dependencies |

## Building from source

Run **`build_windows.bat`** (double-click it, or run it from a command prompt in this folder). It needs Python 3.11 or newer on the PATH; it sets up a local `.venv`, installs the requirements and PyInstaller, and builds `dist\Generate 3D Face Mesh.exe`.

Releases are made the same way: the GitHub **Release** workflow (`.github/workflows/release.yml`, run from the Actions tab with a version such as `v1.2.3`) runs `build_windows.bat`, then publishes `Generate-3D-Face-Mesh-vX.Y.Z-windows-x64.zip` holding the program, `README.md`, `LICENSE` and `app_image.jpg`.

## Building on Linux and macOS

```bash
sh build_linux.sh   # Linux
sh build_mac.sh     # macOS
```

On Ubuntu, Debian and Mint the Linux scripts install the system packages they need (`sudo` asks for your password).

Needs Python 3.11+ with venv (Debian/Ubuntu: `sudo apt install python3-venv`). The program is written to `dist/`. Windows, Linux and macOS build files are included, but only Windows has been tested thoroughly. The release download is for Windows. On a Mac, get Python from Homebrew (`brew install python@3.12`).

## License

Licensed under the **GNU General Public License v3.0** (GPL-3.0). Free to use and change; if you share a modified version, you must share its source under the same license. See [LICENSE](LICENSE).

© 2026 Jeff Molofee

The MediaPipe files in `static/vendor/mediapipe` are Google's (Apache-2.0) and keep their own license.

## Support

If you find this project useful, you can support my work on [Ko-fi](https://ko-fi.com/nehegl).

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/nehegl)
