export async function submitUrl(urls: string[]) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 120000);

  try {
    const res = await fetch("http://127.0.0.1:8000/api/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ urls }),
      signal: controller.signal
    });

    clearTimeout(timeout);

    const data = await res.json();

    if (!res.ok) {
      throw new Error(data?.detail || "Scan failed");
    }

    // 🔥 NORMALIZE RESPONSE (IMPORTANT FIX)
    return {
      status: data.status || "UNKNOWN",
      queued: data.queued || 0,
      removed: data.removed || 0,
      results: Array.isArray(data.results) ? data.results : []
    };

  } catch (e: any) {
    if (e.name === "AbortError") {
      throw new Error("Scan timeout");
    }
    throw e;
  }
}