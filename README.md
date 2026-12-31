# Generate 3D Face Mesh

**Runs on Windows, Linux and macOS.** The release download is for Windows; on Linux and macOS, run `sh setup.sh` from the source. macOS is untested.

## Setup (from the source code)

To build the Linux and Mac version, download the source code first: **Code**, then **Download ZIP** (or `git clone`). The release download is only the Windows program.

Run `setup.bat` (Windows) or `sh setup.sh` (Linux, macOS). It prepares everything the first time, then lets you **start the app**, **start the web page** or **build an .exe**.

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

## What's New

### v2.0.1

- **Fixed:** when the scan cannot start, the message now says what failed instead of always blaming the camera.

### v2.0.0

- **Fixed:** the program no longer keeps running after its window or tab is closed.
- **Added:** build scripts for Linux and macOS (only Windows has been tested thoroughly).

## Running it

**Release (Windows):** download the zip from [Releases](../../releases), extract it and run `Generate 3D Face Mesh.exe`. No installation required.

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

## License

Licensed under the **GNU General Public License v3.0** (GPL-3.0). Free to use and change; if you share a modified version, you must share its source under the same license. See [LICENSE](LICENSE).

© 2026 Jeff Molofee

The MediaPipe files in `static/vendor/mediapipe` are Google's (Apache-2.0) and keep their own license.

## Support

If you find this project useful, you can support my work on [Ko-fi](https://ko-fi.com/nehegl).

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/nehegl)
