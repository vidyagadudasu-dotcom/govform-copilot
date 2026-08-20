import { Routes, Route, Link } from "react-router-dom";
import Home from "./pages/Home";
import Services from "./pages/Services";
import ServiceDetails from "./pages/ServiceDetails";
import Chatbot from "./pages/Chatbot";
import Applications from "./pages/Applications";

export default function App() {
  return (
    <>
      <header className="nav">
        <Link className="brand" to="/">◈ GovForm Copilot</Link>
        <nav>
          <Link to="/services">Services</Link>
          <Link to="/chat">AI Assistant</Link>
          <Link to="/applications">Applications</Link>
        </nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/services" element={<Services />} />
          <Route path="/services/:slug" element={<ServiceDetails />} />
          <Route path="/chat" element={<Chatbot />} />
          <Route path="/applications" element={<Applications />} />
        </Routes>
      </main>
      <footer className="footer">
        <strong>GovForm Copilot</strong>
        <span>AI guides. Official sources decide.</span>
      </footer>
    </>
  );
}
