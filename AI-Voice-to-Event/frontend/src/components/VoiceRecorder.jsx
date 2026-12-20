import { useRef, useState } from "react";
import { processVoice } from "../services/api";

export default function VoiceRecorder({ onResult }) {
  const [recording, setRecording] = useState(false);
  const [loading, setLoading] = useState(false);
  const recorderRef = useRef(null);   // holds the MediaRecorder between renders
  const chunksRef = useRef([]);       // audio arrives in small chunks while recording

  const start = async () => {
    // Asks the browser for microphone permission (needs https or localhost).
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const recorder = new MediaRecorder(stream);
    chunksRef.current = [];

    recorder.ondataavailable = (e) => chunksRef.current.push(e.data);

    recorder.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());          // turn the mic off
      const blob = new Blob(chunksRef.current, { type: "audio/webm" });
      setLoading(true);
      try {
        onResult(await processVoice(blob));                 // pass the draft up to the page
      } catch (err) {
        alert(err.message);
      } finally {
        setLoading(false);
      }
    };

    recorder.start();
    recorderRef.current = recorder;
    setRecording(true);
  };

  const stop = () => {
    recorderRef.current.stop();   // triggers onstop above
    setRecording(false);
  };

  return (
    <div className="recorder">
      <button onClick={recording ? stop : start} disabled={loading}>
        {loading ? "Processing..." : recording ? "⏹ Stop" : "🎤 Speak"}
      </button>
    </div>
  );
}
