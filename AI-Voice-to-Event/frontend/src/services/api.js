// Base URL of the FastAPI server. Change it here when you deploy.
const BASE = "http://localhost:8000";

// Sends the recorded audio blob to the backend and gets back the parsed draft.
export async function processVoice(audioBlob) {
  const form = new FormData();
  form.append("audio", audioBlob, "recording.webm"); // field name must match FastAPI's `audio`
  const res = await fetch(`${BASE}/voice/process`, { method: "POST", body: form });
  if (!res.ok) throw new Error((await res.json()).detail || "Voice processing failed");
  return res.json();
}

export async function saveEvent(event) {
  const res = await fetch(`${BASE}/events`, {
    method: "POST",
    headers: { "Content-Type": "application/json" }, // JSON body, unlike the audio upload above
    body: JSON.stringify(event),
  });
  if (!res.ok) throw new Error("Could not save event");
  return res.json();
}

export async function getEvents() {
  const res = await fetch(`${BASE}/events`);
  return res.json();
}

export async function deleteEvent(id) {
  await fetch(`${BASE}/events/${id}`, { method: "DELETE" });
}
