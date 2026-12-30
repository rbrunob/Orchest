import { API_BASE_PATH } from "@/config";

type HealthResponse = {
    status: "ok";
}

export async function getHealth(): Promise<HealthResponse> {
    const response = await fetch(`${API_BASE_PATH}/health`);
    if (!response.ok) throw new Error(`Failed to fetch API health: ${response.statusText}`);

    const data: unknown = await response.json();

    if (typeof data === "object" && data !== null && "status" in data && data.status === "ok") {
        return { status: data.status };
    }

    throw new Error("Invalid API health response");
}