"use client";

import { useEffect, useState } from "react";
import { getHealth } from "@/lib/api";

// Starter page. It only checks that the front end can reach the back end.
// Replace it with the route map and traversal view when that work starts.
export default function Home() {
  const [status, setStatus] = useState<string | null | undefined>(undefined);

  useEffect(() => {
    getHealth().then(setStatus);
  }, []);

  const label =
    status === undefined
      ? "checking..."
      : status
        ? `running (${status})`
        : "not reachable, start it first";

  return (
    <main style={{ padding: "2rem", maxWidth: 720 }}>
      <h1>Safest Route Planning</h1>
      <p>COMP 8700, Team T02. Search algorithms on a street map with risk scores.</p>
      <p>
        Back end: <strong>{label}</strong>
      </p>
    </main>
  );
}
