import { useState } from "react";
import api from "./api";

function Login({ onLogin }) {
  const [humanId, setHumanId] = useState("");
  const [apiKey, setApiKey] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event) {
    event.preventDefault();

    setError("");
    setLoading(true);

    try {
      const response = await api.post("/auth/login", {
        human_id: humanId,
        api_key: apiKey,
      });

      onLogin(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        "Login failed. Please check your credentials."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="login-page">
      <div className="login-card">
        <h1>Infinite Intelligence</h1>

        <p className="login-subtitle">
          AI Agent Governance Platform
        </p>

        <form onSubmit={handleSubmit}>
          <label>
            Human ID
            <input
              type="text"
              value={humanId}
              onChange={(event) => setHumanId(event.target.value)}
              placeholder="human-001"
              required
            />
          </label>

          <label>
            API Key
            <input
              type="password"
              value={apiKey}
              onChange={(event) => setApiKey(event.target.value)}
              placeholder="Enter your API key"
              required
            />
          </label>

          {error && (
            <div className="login-error">
              {error}
            </div>
          )}

          <button type="submit" disabled={loading}>
            {loading ? "Signing in..." : "Sign in"}
          </button>
        </form>
      </div>
    </div>
  );
}

export default Login;