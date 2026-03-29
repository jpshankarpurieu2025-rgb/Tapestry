# Tapestry — Loom-style web recorder (Flask)

**Repository:** [github.com/jpshankarpurieu2025-rgb/Tapestry](https://github.com/jpshankarpurieu2025-rgb/Tapestry)

**Landing page + `/studio`** — record screen + mic in the browser, no time limit, download WebM.

## Run it (do this exactly)

**Option A — macOS:** double-click **`run_tapestry.command`** (opens Terminal and starts the server).

**Option B — Terminal:**

```bash
cd "/Users/jayshankarpure/PP Final Project"
pip install -r requirements.txt
python app.py
```

**Then in Chrome paste this full URL** (the `:8080` part is required):

| Page | URL |
|------|-----|
| Home | **http://127.0.0.1:8080** |
| Studio | **http://127.0.0.1:8080/studio** |

If you open only `http://127.0.0.1` with **no port**, the browser uses port **80**, nothing is listening → **ERR_CONNECTION_REFUSED**.  
Port **5000** on Mac is often **AirPlay** → **403**. This app uses **8080** on purpose.

Stop the server: focus Terminal → **Ctrl+C**.

See also **`START_HERE.txt`**.

## Course note (Python-only policy)

- **Flask + templates** = Python / HTML.
- **Recording in the browser** = `static/js/studio.js` (browsers require JS for `MediaRecorder`).
- Strict “all code Python” → use **`launch_record.py`** (desktop) as the fully-Python piece; this site is a normal Loom-style web client.

## Desktop app (optional)

```bash
python launch_record.py
```

## Project layout

| Path | Role |
|------|------|
| `app.py` | Flask app (port **8080**) |
| `run_tapestry.command` | One double-click start on Mac |
| `templates/`, `static/` | Web UI |
| `launch_record.py` | Tkinter + MP4 recorder |
