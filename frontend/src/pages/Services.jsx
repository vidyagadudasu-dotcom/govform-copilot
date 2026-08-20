import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api } from "../services/api";

export default function Services() {
  const [services, setServices] = useState([]);
  const [params] = useSearchParams();
  const q = params.get("q") || "";

  useEffect(() => {
    api.get("/services/", { params: q ? { q } : {} }).then(r => setServices(r.data));
  }, [q]);

  return (
    <section className="page">
      <div className="eyebrow">Government services</div>
      <h2>{q ? `Results for “${q}”` : "Start with a service"}</h2>
      <p className="muted">Demo knowledge is intentionally limited. Verify live requirements from official sources before use.</p>
      <div className="cards">
        {services.map(s => (
          <Link className="card" to={`/services/${s.slug}`} key={s.id}>
            <div className="icon">▣</div>
            <h3>{s.name}</h3>
            <p>{s.description}</p>
            <small>{s.state_label} · Verified {s.last_verified}</small>
          </Link>
        ))}
      </div>
    </section>
  );
}
