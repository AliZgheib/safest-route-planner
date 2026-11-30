// One place for talking to the back end. Add a function here for each new endpoint.
const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export async function getHealth(): Promise<string | null> {
  try {
    const res = await fetch(`${API_URL}/api/health`, { cache: "no-store" });
    if (!res.ok) return null;
    const body = (await res.json()) as { status: string };
    return body.status;
  } catch {
    return null;
  }
}
