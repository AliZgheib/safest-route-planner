import type { Metadata } from "next";
import Image from "next/image";
import { team } from "@/lib/team";

export const metadata: Metadata = { title: "Team" };

export default function TeamPage() {
  return (
    <main>
      <section className="hero compact">
        <div className="container">
          <p className="eyebrow">Team T02</p>
          <h1>The team</h1>
          <p className="hero-lead">
            Five students in COMP 8700 Introduction to Artificial Intelligence, University of
            Windsor.
          </p>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="team-grid">
            {team.map((m) => (
              <article key={m.name} className="card member">
                {m.photo ? (
                  <div className="photo-wrap">
                    <Image
                      className="photo"
                      src={m.photo}
                      alt={m.name}
                      width={512}
                      height={512}
                      style={{ transform: `scale(${m.zoom ?? 1})` }}
                    />
                  </div>
                ) : (
                  <div className="monogram" aria-hidden="true">
                    {m.initials}
                  </div>
                )}
                <h3>{m.name}</h3>
                {m.focus && m.focus.length > 0 && (
                  <ul className="tags">
                    {m.focus.map((f) => (
                      <li key={f}>{f}</li>
                    ))}
                  </ul>
                )}
              </article>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
