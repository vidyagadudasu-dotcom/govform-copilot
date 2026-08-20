import { useEffect, useState } from "react";
import { api } from "../services/api";

export default function Applications() {
  const [items, setItems] = useState([]);
  useEffect(() => {
    api.get("/applications/").then(r => setItems(r.data));
  }, []);

  return (
    <section className="page">
      <div className="eyebrow">My applications</div>
      <h2>Track what you've started</h2>
      <div className="table">
        {items.length === 0 ? (
          <div className="empty">No applications yet. In the next phase, we'll add the save-application flow.</div>
        ) : items.map(item => (
          <div className="row" key={item.id}>
            <div><b>{item.service_name}</b><small>{item.application_id || "No application ID"}</small></div>
            <span className={`status ${item.status}`}>{item.status.replace("_", " ")}</span>
          </div>
        ))}
      </div>
    </section>
  );
}
