import { useEffect, useState } from "react";
import { getEvents, deleteEvent } from "../services/api";
import EventCard from "../components/EventCard";
import CalendarView from "../components/CalendarView";

export default function Events() {
  const [events, setEvents] = useState([]);

  const load = async () => setEvents(await getEvents());

  useEffect(() => { load(); }, []);            // fetch once when the page opens

  const handleDelete = async (id) => {
    await deleteEvent(id);
    load();                                    // refresh the list after deleting
  };

  return (
    <div className="page">
      <CalendarView events={events} />
      <div className="grid">
        {events.map((e) => <EventCard key={e.id} event={e} onDelete={handleDelete} />)}
      </div>
    </div>
  );
}
