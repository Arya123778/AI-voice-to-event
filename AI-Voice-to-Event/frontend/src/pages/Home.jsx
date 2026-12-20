import { useState } from "react";
import VoiceRecorder from "../components/VoiceRecorder";
import EventCard from "../components/EventCard";
import { saveEvent } from "../services/api";

export default function Home() {
  const [result, setResult] = useState(null);   // the full response from /voice/process

  const handleSave = async (event) => {
    await saveEvent(event);
    alert("Event saved!");
    setResult(null);                            // clear the draft after saving
  };

  return (
    <div className="page">
      <h1>Say something like: "Schedule a team meeting with Rahul next Friday at 5 pm"</h1>
      <VoiceRecorder onResult={setResult} />

      {result && (
        <>
          {/* Show what Whisper heard so the user can spot recognition mistakes */}
          <p><b>Heard:</b> {result.transcript}</p>

          {/* Show validation problems from the backend validator */}
          {result.errors?.map((err, i) => <p key={i} className="error">⚠ {err}</p>)}

          {/* Only show the card if an event was actually extracted and it is valid */}
          {result.event && result.errors.length === 0 && (
            <EventCard event={result.event} onSave={handleSave} />
          )}

          {result.intent !== "create_event" && (
            <p>Detected intent: {result.intent} (not supported on this screen yet)</p>
          )}
        </>
      )}
    </div>
  );
}
