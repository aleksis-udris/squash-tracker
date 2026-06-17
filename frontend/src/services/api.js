// Frontend and backend are deployed independently. The API base URL comes
// from an env var so the same build can point at localhost while developing
// and at a real backend host in production. See .env.example.
const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "";

class ApiError extends Error {
  constructor(message, status) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

export async function getJSON(path) {
  let res;
  try {
    res = await fetch(`${API_BASE}${path}`);
  } catch {
    throw new ApiError("Could not reach the API. Check your connection.", 0);
  }
  if (!res.ok) {
    throw new ApiError(`Request to ${path} failed (HTTP ${res.status})`, res.status);
  }
  return res.json();
}

export { ApiError, API_BASE };
