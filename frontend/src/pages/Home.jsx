import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

export default function Home() {
  const [query, setQuery] = useState("");
  const navigate = useNavigate();

  function submit(e) {
    e.preventDefault();
    navigate(query ? `/services?q=${encodeURIComponent(query)}` : "/chat");
  }

  return (
    <section className="hero">
      <div className="eyebrow">AI-powered • source-backed • citizen-first</div>
      <h1>Understand.<br />Prepare.<br />Apply. <span>Done.</span></h1>
      <p className="lead">
        A simple guide to Indian government services. Describe what you need in normal language,
        understand the process, and reach the correct official source.
      </p>

      <form className="search" onSubmit={submit}>
        <input
          value={query}
          onChange={e => setQuery(e.target.value)}
          placeholder="e.g. I need an income certificate for a scholarship"
        />
        <button>Find help →</button>
      </form>

      <div className="hero-actions">
        <Link className="primary" to="/chat">Talk to GovForm Copilot</Link>
        <Link className="secondary" to="/services">Explore services</Link>
      </div>

      <div className="trust-row">
        <div><b>01</b><span>Understand your need</span></div>
        <div><b>02</b><span>Check guidance</span></div>
        <div><b>03</b><span>Use official sources</span></div>
        <div><b>04</b><span>Track your application</span></div>
      </div>
    </section>
  );
}
