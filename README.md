# Tapestry

**Repo:** [github.com/jpshankarpurieu2025-rgb/Tapestry](https://github.com/jpshankarpurieu2025-rgb/Tapestry)

Flask site: home + **`/studio`** (browser screen + mic recording, download WebM).

## Dependencies

**Python:** 3.10+ recommended. Install everything with:

```bash
pip install -r requirements.txt
```

| Package | Required for |
|---------|----------------|
| `flask` | Web app (`app.py`) |
| `opencv-python-headless`, `mss`, `numpy` | Desktop screen capture (`launch_record.py`) |
| `sounddevice`, `soundfile` | Desktop microphone |
| `imageio-ffmpeg` | Bundled `ffmpeg` for muxing desktop video + audio |

The browser studio uses **Chrome or Edge** (standard `MediaRecorder` / `getDisplayMedia` APIs; no extra npm build). Desktop mic capture may need **PortAudio** on some systems (see below).

## Run

```bash
git clone https://github.com/jpshankarpurieu2025-rgb/Tapestry.git
cd Tapestry
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:8080** (studio: **http://127.0.0.1:8080/studio**). Use Chrome or Edge. **Ctrl+C** stops the server.

On **macOS**, you can start the same server by double-clicking **`run_tapestry.command`** (may need `chmod +x run_tapestry.command` once).

## Desktop recorder (Python-only)

```bash
pip install -r requirements.txt   # includes OpenCV, mss, mic libs, imageio-ffmpeg
python launch_record.py           # Tkinter UI; or python launch_record.py --cli for screen-only until Ctrl+C
```

Microphone capture needs [PortAudio](https://www.portaudio.com/) (often already present on macOS; on Linux install `portaudio19-dev` or equivalent).

## Layout

| Path | Role |
|------|------|
| `app.py` | Flask app (`/`, `/studio`) |
| `launch_record.py` | Desktop screen + mic recorder (Tkinter / `--cli`) |
| `run_tapestry.command` | macOS shortcut to run `python3 app.py` |
| `report.tex` | Course report (compile to PDF for submission) |
| `templates/` | HTML |
| `static/` | CSS + `studio.js` (MediaRecorder) |

Recording in the browser is implemented in **`static/js/studio.js`**; Flask only serves the pages.
