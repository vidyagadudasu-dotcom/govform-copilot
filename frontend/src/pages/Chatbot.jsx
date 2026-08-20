import { useState } from "react";
import { api } from "../services/api";

export default function Chatbot() {
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hi! Tell me what government service you need help with. You can ask in simple language." }
  ]);
  const [input, setInput] = useState("");
  const [sessionKey, setSessionKey] = useState("");

  async function send(e) {
    e.preventDefault();
    const text = input.trim();
    if (!text) return;
    setMessages(m => [...m, { role: "user", content: text }]);
    setInput("");
    try {
      const { data } = await api.post("/chatbot/", { message: text, session_key: sessionKey });
      setSessionKey(data.session_key);
      setMessages(m => [...m, {
        role: "assistant",
        content: data.message.content,
        service: data.service
      }]);
    } catch {
      setMessages(m => [...m, { role: "assistant", content: "I couldn't reach the server. Make sure the Django backend is running." }]);
    }
  }

  return (
    <section className="chat-page">
      <div className="chat-head">
        <div className="eyebrow">GovForm Copilot</div>
        <h2>What do you need help with?</h2>
        <p>Ask naturally. The MVP answers from its service knowledge and shows the source used.</p>
      </div>
      <div className="chat-window">
        {messages.map((m, i) => (
          <div className={`bubble ${m.role}`} key={i}>
            <div>{m.content}</div>
            {m.service && (
              <div className="mini-source">
                <b>{m.service.name}</b>
                <a href={m.service.source_url} target="_blank" rel="noreferrer">Official source ↗</a>
              </div>
            )}
          </div>
        ))}
      </div>
      <form className="chat-input" onSubmit={send}>
        <input value={input} onChange={e => setInput(e.target.value)} placeholder="e.g. What documents do I need for an income certificate?" />
        <button>Send</button>
      </form>
      <div className="suggestions">
        {["What is an income certificate?", "What documents do I need?", "How do I apply for a caste certificate?"].map(s =>
          <button key={s} onClick={() => setInput(s)}>{s}</button>
        )}
      </div>
    </section>
  );
}
