(() => {
  const $ = (id) => document.getElementById(id);
  const btnStart = $("btnStart");
  const btnStop = $("btnStop");
  const status = $("status");
  const timerEl = $("timer");
  const dl = $("dl");

  let mediaRecorder = null;
  let chunks = [];
  let stream = null;
  let t0 = 0;
  let tickId = 0;

  function setStatus(msg) {
    status.textContent = msg;
  }

  function pad(n) {
    return String(n).padStart(2, "0");
  }

  function tick() {
    const s = Math.floor((Date.now() - t0) / 1000);
    timerEl.textContent = `${pad(Math.floor(s / 60))}:${pad(s % 60)}`;
    tickId = requestAnimationFrame(tick);
  }

  btnStart.onclick = async () => {
    chunks = [];
    dl.classList.add("hidden");
    setStatus("Choose screen, window, or tab…");
    try {
      stream = await navigator.mediaDevices.getDisplayMedia({
        video: true,
        audio: true,
      });
      const mime = MediaRecorder.isTypeSupported("video/webm;codecs=vp9,opus")
        ? "video/webm;codecs=vp9,opus"
        : "video/webm";
      mediaRecorder = new MediaRecorder(stream, { mimeType: mime });
      mediaRecorder.ondataavailable = (e) => {
        if (e.data.size) chunks.push(e.data);
      };
      mediaRecorder.onstop = () => {
        const blob = new Blob(chunks, { type: mediaRecorder.mimeType || "video/webm" });
        const url = URL.createObjectURL(blob);
        const name = `tapestry-${Date.now()}.webm`;
        dl.href = url;
        dl.download = name;
        dl.classList.remove("hidden");
        dl.textContent = "Download " + name;
        dl.click();
        stream.getTracks().forEach((t) => t.stop());
        stream = null;
        setStatus("Saved. Start again for another take.");
        btnStart.disabled = false;
        btnStop.disabled = true;
        cancelAnimationFrame(tickId);
        timerEl.textContent = "00:00";
      };
      stream.getVideoTracks()[0].onended = () => {
        if (mediaRecorder && mediaRecorder.state === "recording") mediaRecorder.stop();
      };
      mediaRecorder.start(1000);
      btnStart.disabled = true;
      btnStop.disabled = false;
      t0 = Date.now();
      tick();
      setStatus("Recording… unlimited length. Stop when finished.");
    } catch (e) {
      setStatus(e.name === "NotAllowedError" ? "Cancelled or blocked." : e.message);
    }
  };

  btnStop.onclick = () => {
    if (mediaRecorder && mediaRecorder.state === "recording") mediaRecorder.stop();
  };
})();
