# Tapestry

**Repo:** [github.com/jpshankarpurieu2025-rgb/Tapestry](https://github.com/jpshankarpurieu2025-rgb/Tapestry)

Flask site: home + **`/studio`** (browser screen + mic recording, download WebM).

## Run

```bash
git clone https://github.com/jpshankarpurieu2025-rgb/Tapestry.git
cd Tapestry
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:8080** (studio: **http://127.0.0.1:8080/studio**). Use Chrome or Edge. **Ctrl+C** stops the server.

## Layout

| Path | Role |
|------|------|
| `app.py` | Flask app (`/`, `/studio`) |
| `templates/` | HTML |
| `static/` | CSS + `studio.js` (MediaRecorder) |

Recording in the tab is implemented in **`static/js/studio.js`**; Flask only serves the pages.
