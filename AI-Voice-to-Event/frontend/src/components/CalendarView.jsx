// npm i react-big-calendar date-fns
import { Calendar, dateFnsLocalizer } from "react-big-calendar";
import { format, parse, startOfWeek, getDay } from "date-fns";
import "react-big-calendar/lib/css/react-big-calendar.css";

// The calendar library needs a "localizer" that tells it how to format dates.
const localizer = dateFnsLocalizer({
  format, parse, startOfWeek, getDay, locales: {},
});

export default function CalendarView({ events }) {
  // Convert backend fields to the shape react-big-calendar expects (title/start/end as Date objects).
  const items = events.map((e) => ({
    title: e.title,
    start: new Date(e.start_time),
    end: new Date(e.end_time),
  }));

  return (
    <div style={{ height: 500 }}>
      <Calendar localizer={localizer} events={items} startAccessor="start" endAccessor="end" />
    </div>
  );
}
