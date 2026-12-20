// Reusable card: used for the editable draft (with Save) AND for saved events (with Delete).
export default function EventCard({ event, onSave, onDelete }) {
  const fmt = (d) => (d ? new Date(d).toLocaleString() : "-");

  return (
    <div className="event-card">
      <h3>{event.title}</h3>
      <p>🕒 {fmt(event.start_time)} → {fmt(event.end_time)}</p>
      {event.location && <p>📍 {event.location}</p>}
      {event.attendees?.length > 0 && <p>👥 {event.attendees.join(", ")}</p>}

      {/* Buttons only appear if the parent passed the matching handler */}
      {onSave && <button onClick={() => onSave(event)}>✅ Confirm & Save</button>}
      {onDelete && <button onClick={() => onDelete(event.id)}>🗑 Delete</button>}
    </div>
  );
}
