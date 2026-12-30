import { afterEach, test, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { HealthStatus } from ".";

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

function mockFetch(response: Response): void {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue(response));
}

test("displays API is healthy when the API responds successfully", async () => {
  mockFetch(Response.json({ status: "ok" }));

  render(<HealthStatus />);
  await screen.findByText("API is healthy");
});

test("displays API is unhealthy when the API responds with an error", async () => {
  mockFetch(new Response(null, { status: 502 }));

  render(<HealthStatus />);
  await screen.findByText("API is unhealthy");
});
