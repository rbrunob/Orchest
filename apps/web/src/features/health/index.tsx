import { useEffect, useState } from "react";
import { getHealth } from "./request";

export function HealthStatus() {
  const [status, setStatus] = useState<"loading" | "ok" | "error">("loading");

  useEffect(() => {
    async function checkHealth() {
      try {
        const health = await getHealth();
        setStatus(health.status);
      } catch {
        setStatus("error");
      }
    }

    checkHealth();
  }, []);

  return (
    <div role="status">
      {status === "loading" && <p>Checking API health…</p>}
      {status === "ok" && <p>API is healthy</p>}
      {status === "error" && <p>API is unhealthy</p>}
    </div>
  );
}
