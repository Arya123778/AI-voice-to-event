import { Link } from "react-router-dom"; // npm i react-router-dom

export default function Navbar() {
  return (
    <nav className="navbar">
      <h2>🎙 Voice2Event</h2>
      <div>
        <Link to="/">Home</Link>
        <Link to="/events">My Events</Link>
      </div>
    </nav>
  );
}
