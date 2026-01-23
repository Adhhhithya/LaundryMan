import { useState } from "react";

function App() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const analyzeFabric = async () => {
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch(
        `${import.meta.env.VITE_API_BASE_URL}/infer`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            image_path: "demo.jpg",
          }),
        }
      );

      const data = await response.json();
      setResult(data);
    } catch (err) {
      alert("Backend not reachable");
    } finally {
      setLoading(false);
    }
  };

  const submitFeedback = async (outcome) => {
    try {
      await fetch(
        `${import.meta.env.VITE_API_BASE_URL}/feedback`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            fabric_id: 1,
            outcome: outcome,
            user_rating:
              outcome === "success"
                ? 5
                : outcome === "minor_issue"
                ? 3
                : 1,
            comment: "UI feedback",
          }),
        }
      );

      alert("Thanks! Feedback recorded.");
    } catch (err) {
      alert("Failed to submit feedback");
    }
  };

  return (
    <div style={{ padding: "2rem", maxWidth: "600px" }}>
      <h1>LaundryMan 🧺</h1>
      <p>AI-powered fabric care assistant</p>

      <button
        onClick={analyzeFabric}
        disabled={loading}
        style={{
          padding: "0.6rem 1rem",
          cursor: loading ? "not-allowed" : "pointer",
          opacity: loading ? 0.6 : 1,
        }}
      >
        {loading
          ? "Analyzing fabric micro-structure..."
          : "Analyze Fabric"}
      </button>

      {result && (
        <>
          <div
            style={{
              marginTop: "1.5rem",
              padding: "1rem",
              border: "1px solid #ddd",
              borderRadius: "8px",
              background: "#fafafa",
            }}
          >
            <h3>Recommended Care Profile</h3>
            <ul>
              <li><b>Fabric:</b> {result.fabric_name}</li>
              <li><b>Confidence:</b> {result.confidence}</li>
              <li><b>Wash Temperature:</b> {result.wash_temp} °C</li>
              <li><b>Spin Speed:</b> {result.spin_speed} RPM</li>
              <li><b>Detergent:</b> {result.detergent_type}</li>
              <li><b>Drying:</b> {result.drying_method}</li>
              <li><b>Risk Level:</b> {result.risk_level}</li>
            </ul>
          </div>

          <div style={{ marginTop: "1rem" }}>
            <p><i>Your feedback helps LaundryMan learn.</i></p>

            <button onClick={() => submitFeedback("success")}>
              👍 Worked well
            </button>{" "}
            <button onClick={() => submitFeedback("minor_issue")}>
              😐 Minor issue
            </button>{" "}
            <button onClick={() => submitFeedback("failure")}>
              👎 Didn't work
            </button>
          </div>
        </>
      )}
    </div>
  );
}

export default App;
