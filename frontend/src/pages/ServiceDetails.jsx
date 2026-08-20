import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api } from "../services/api";

export default function ServiceDetails() {
  const { slug } = useParams();
  const [service, setService] = useState(null);

  useEffect(() => {
    api.get(`/services/${slug}/`).then(r => setService(r.data));
  }, [slug]);

  if (!service) return <section className="page"><p>Loading…</p></section>;

  return (
    <section className="page detail">
      <div className="eyebrow">{service.state_label} · {service.department}</div>
      <h2>{service.name}</h2>
      <p className="lead">{service.description}</p>

      <div className="journey">
        <span>1 Understand</span><span>2 Eligibility</span><span>3 Documents</span><span>4 Apply</span><span>5 Track</span>
      </div>

      <div className="grid-2">
        <article className="panel"><h3>Eligibility</h3><p>{service.eligibility}</p></article>
        <article className="panel"><h3>How to apply</h3><p>{service.application_process}</p></article>
      </div>

      <article className="panel">
        <h3>Documents</h3>
        <ul>{service.requirements.map(r => <li key={r.id}>{r.required ? "✓" : "○"} {r.name}</li>)}</ul>
      </article>

      <div className="source">
        <strong>🛡 Official source</strong>
        <span>{service.source_name} · Last verified {service.last_verified}</span>
        <a href={service.source_url} target="_blank" rel="noreferrer">View source ↗</a>
      </div>

      <div className="hero-actions">
        <a className="primary" href={service.official_url || service.source_url} target="_blank" rel="noreferrer">Open official portal</a>
        <Link className="secondary" to="/chat">Ask the AI assistant</Link>
      </div>
    </section>
  );
}
