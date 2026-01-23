import { useState } from "react";

function App() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [selectedImage, setSelectedImage] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);

  const handleImageUpload = (event) => {
    const file = event.target.files[0];
    if (!file) return;

    setSelectedImage(file);
    setPreviewUrl(URL.createObjectURL(file));
  };

  const handleCameraCapture = (event) => {
    const file = event.target.files[0];
    if (!file) return;

    setSelectedImage(file);
    setPreviewUrl(URL.createObjectURL(file));
  };

  const analyzeFabric = async () => {
    if (!selectedImage) {
      alert("Please upload or capture an image first");
      return;
    }

    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append("image", selectedImage);
    formData.append("source", "upload");
    formData.append("demo_mode", "true");

    try {
      const response = await fetch(
        `${import.meta.env.VITE_API_BASE_URL}/infer/image`,
        {
          method: "POST",
          body: formData,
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

      <div style={{ marginBottom: "1rem" }}>
        <label>
          <b>Upload Fabric Image</b><br />
          <input type="file" accept="image/*" onChange={handleImageUpload} />
        </label>

        <br /><br />

        <label>
          <b>Use Camera</b><br />
          <input
            type="file"
            accept="image/*"
            capture="environment"
            onChange={handleCameraCapture}
          />
        </label>
      </div>

      {previewUrl && (
        <div style={{ marginBottom: "1rem" }}>
          <p><b>Preview:</b></p>
          <img
            src={previewUrl}
            alt="Fabric preview"
            style={{ width: "200px", borderRadius: "8px" }}
          />
        </div>
      )}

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
              <li><b>Fabric:</b> {result.fabric_analysis.fabric_type}</li>
              <li><b>Confidence:</b> {result.fabric_analysis.confidence}</li>
              <li><b>Wash Temperature:</b> {result.wash_recommendation.wash_temperature} °C</li>
              <li><b>Spin Speed:</b> {result.wash_recommendation.spin_speed} RPM</li>
              <li><b>Detergent:</b> {result.wash_recommendation.detergent_type}</li>
              <li><b>Drying:</b> {result.wash_recommendation.drying_method}</li>
              <li><b>Risk Level:</b> {result.wash_recommendation.risk_level}</li>
            </ul>

            {result.explainability?.gradcam_available && (
              <div style={{ marginTop: "1rem" }}>
                <h4>Model Attention (Explainability)</h4>
                <img
                  src={`${import.meta.env.VITE_API_BASE_URL}${result.explainability.gradcam_image_url}`}
                  alt="Grad-CAM"
                  style={{ width: "200px", borderRadius: "8px" }}
                />
                <p style={{ fontSize: "0.9rem" }}>
                  {result.explainability.explanation}
                </p>
              </div>
            )}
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
