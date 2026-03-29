"""
LaunchRecord — Loom-style screen + mic recorder (desktop, Python only).
Web tools like Loom or Darshan use the browser; this uses Tkinter + OpenCV + mss.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from datetime import datetime
from pathlib import Path

import cv2
import mss
import numpy as np

FPS = 12
AUDIO_SR = 44100


def _record_screen_loop(stop: threading.Event, tmp_video: str) -> None:
    with mss.mss() as sct:
        mon = sct.monitors[1]
        w, h = mon["width"], mon["height"]
        writer = cv2.VideoWriter(
            tmp_video, cv2.VideoWriter_fourcc(*"mp4v"), FPS, (w, h)
        )
        dt, next_t = 1 / FPS, time.perf_counter()
        try:
            while not stop.is_set():
                writer.write(cv2.cvtColor(np.asarray(sct.grab(mon)), cv2.COLOR_BGRA2BGR))
                next_t += dt
                time.sleep(max(0, next_t - time.perf_counter()))
        finally:
            writer.release()


def _record_mic_loop(stop: threading.Event, tmp_wav: str) -> bool:
    try:
        import sounddevice as sd
        import soundfile as sf
    except ImportError:
        return False
    chunks: list[np.ndarray] = []
    try:
        while not stop.is_set():
            n = int(AUDIO_SR * 0.4)
            block = sd.rec(n, samplerate=AUDIO_SR, channels=1, dtype="float32")
            sd.wait()
            chunks.append(block)
        if chunks:
            sf.write(tmp_wav, np.concatenate(chunks, axis=0), AUDIO_SR)
            return True
    except Exception:
        pass
    return False


def _mux_ffmpeg(video: str, audio: str | None, out: str) -> bool:
    try:
        import imageio_ffmpeg as io
    except ImportError:
        return False
    exe = io.get_ffmpeg_exe()
    if audio and Path(audio).stat().st_size > 1000:
        r = subprocess.run(
            [
                exe, "-y", "-i", video, "-i", audio,
                "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart",
                out,
            ],
            capture_output=True,
            text=True,
        )
        return r.returncode == 0
    shutil.copy2(video, out)
    return True


def run_cli() -> None:
    stop = threading.Event()
    tmp = Path(tempfile.gettempdir()) / f"lr_{datetime.now():%H%M%S}.mp4"
    path = Path.cwd() / f"launch_demo_{datetime.now():%Y%m%d_%H%M%S}.mp4"
    print("Recording… Ctrl+C to stop →", path, flush=True)

    def bail(*_: object) -> None:
        stop.set()

    def worker() -> None:
        _record_screen_loop(stop, str(tmp))

    t = threading.Thread(target=worker, daemon=True)
    t.start()
    try:
        while t.is_alive():
            t.join(0.2)
    except KeyboardInterrupt:
        bail()
    t.join()
    shutil.move(str(tmp), path)
    print("Saved:", path)


class LaunchRecordApp:
    def __init__(self) -> None:
        import tkinter as tk
        from tkinter import filedialog, messagebox

        self._tk, self._filedialog, self._msg = tk, filedialog, messagebox
        self.root = tk.Tk()
        self.root.title("LaunchRecord")
        self.root.minsize(380, 220)
        self._stop = threading.Event()
        self._busy = False
        self._final_path: str | None = None
        self._tmp_video = self._tmp_audio = ""

        pad = {"padx": 14, "pady": 8}
        tk.Label(
            self.root,
            text="Record your screen + microphone\n(Unlimited length -- stop when you are done)",
            justify="center",
        ).pack(**pad)
        self.timer = tk.Label(self.root, text="00:00", font=("Helvetica", 18))
        self.timer.pack()
        self.status = tk.Label(self.root, text="Choose where to save, then Start", fg="#444")
        self.status.pack(**pad)
        bf = tk.Frame(self.root)
        bf.pack(**pad)
        self.btn_start = tk.Button(bf, text="Start recording", command=self._start, width=16)
        self.btn_start.pack(side=tk.LEFT, padx=4)
        self.btn_stop = tk.Button(bf, text="Stop & save", command=self._stop_click, width=16, state=tk.DISABLED)
        self.btn_stop.pack(side=tk.LEFT, padx=4)

    def _tick(self) -> None:
        if not self._busy:
            return
        elapsed = int(time.perf_counter() - self._t0)
        self.timer.config(text=f"{elapsed // 60:02d}:{elapsed % 60:02d}")
        self.root.after(500, self._tick)

    def _start(self) -> None:
        path = self._filedialog.asksaveasfilename(
            defaultextension=".mp4",
            filetypes=[("MP4 video", "*.mp4")],
            initialfile=f"LaunchRecord_{datetime.now():%Y%m%d_%H%M%S}.mp4",
        )
        if not path:
            return
        self._final_path = path
        td = Path(tempfile.gettempdir())
        self._tmp_video = str(td / f"lr_v_{datetime.now():%H%M%S}.mp4")
        self._tmp_audio = str(td / f"lr_a_{datetime.now():%H%M%S}.wav")
        self._stop.clear()
        self._busy = True
        self._t0 = time.perf_counter()
        self.btn_start.config(state=tk.DISABLED)
        self.btn_stop.config(state=tk.NORMAL)
        self.status.config(text="Recording…", fg="#0a0")
        self._tick()

        def video() -> None:
            _record_screen_loop(self._stop, self._tmp_video)

        def audio() -> None:
            self._had_audio = _record_mic_loop(self._stop, self._tmp_audio)

        self._had_audio = False
        self._tv = threading.Thread(target=video, daemon=True)
        self._ta = threading.Thread(target=audio, daemon=True)
        self._tv.start()
        self._ta.start()

    def _stop_click(self) -> None:
        if not self._busy:
            return
        self.btn_stop.config(state=tk.DISABLED)
        self.status.config(text="Finishing…", fg="#444")
        self._stop.set()

        def work() -> None:
            self._tv.join(timeout=600)
            self._ta.join(timeout=120)
            out = self._final_path
            ok = False
            if out and Path(self._tmp_video).exists():
                wav = self._tmp_audio if getattr(self, "_had_audio", False) else None
                ok = _mux_ffmpeg(self._tmp_video, wav, out)
                if not ok and Path(self._tmp_video).exists():
                    shutil.copy2(self._tmp_video, out)
                    ok = True
            for p in (self._tmp_video, self._tmp_audio):
                if p and Path(p).exists():
                    Path(p).unlink()
            self.root.after(0, lambda: self._done(ok, out or ""))

        threading.Thread(target=work, daemon=True).start()

    def _done(self, ok: bool, out: str) -> None:
        self._busy = False
        self.btn_start.config(state=tk.NORMAL)
        self.status.config(text="Choose where to save, then Start" if ok else "Error — try again", fg="#444" if ok else "#a00")
        if ok:
            self._msg.showinfo("Saved", f"Recording saved:\n{out}")
        else:
            self._msg.showerror("Error", "Could not save recording.")
        self.timer.config(text="00:00")

    def run(self) -> None:
        self.root.mainloop()


def main() -> None:
    p = argparse.ArgumentParser(description="LaunchRecord — screen + mic demo recorder")
    p.add_argument("--cli", action="store_true", help="No window: record screen only until Ctrl+C")
    a = p.parse_args()
    if a.cli:
        run_cli()
    else:
        LaunchRecordApp().run()


if __name__ == "__main__":
    main()
