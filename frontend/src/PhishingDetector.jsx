import { useState } from "react";
import { BrainCircuit, Search, ShieldAlert, ShieldCheck, AlertTriangle } from "lucide-react";
import "./PhishingDetector.css";

const API = "http://127.0.0.1:8000/api/security/phishing";

export default function PhishingDetector() {
  const [message, setMessage] = useState("");
  const [model, setModel] = useState("Linear SVM");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeMessage = async () => {
    if (!message.trim()) {
      setError("Please enter a message to analyze.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(`${API}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message, model })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Analysis failed.");
      }

      setResult(data.analysis || data);
    } catch (err) {
      setError(err.message || "Could not connect to the analysis service.");
    } finally {
      setLoading(false);
    }
  };

  const explanation = result?.explanation;
  const indicators = typeof explanation === "object" && explanation !== null
    ? explanation
    : null;

  const isPhishing = String(
    result?.predicted_label || result?.result || ""
  ).toLowerCase().includes("phish");

  return (
    <div className="phishing-page">
      <div className="phishing-header">
        <div>
          <span className="phishing-eyebrow">AI SECURITY MODULE</span>
          <h1>AI Phishing Detector</h1>
          <p>Analyze suspicious messages using machine learning.</p>
        </div>
        <div className="phishing-header-icon"><BrainCircuit size={30} /></div>
      </div>

      <div className="phishing-workspace">
        <div className="phishing-panel">
          <div className="phishing-panel-title">
            <Search size={19} />
            <h2>Message Analysis</h2>
          </div>

          <label className="phishing-label">Message to analyze</label>
          <textarea
            className="phishing-textarea"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Paste an email, SMS, or suspicious message here..."
            rows={8}
          />

          <label className="phishing-label">Machine Learning Model</label>
          <select
            className="phishing-select"
            value={model}
            onChange={(e) => setModel(e.target.value)}
          >
            <option value="Linear SVM">Linear SVM</option>
            <option value="Logistic Regression">Logistic Regression</option>
            <option value="Naive Bayes">Naive Bayes</option>
          </select>

          <button
            className="phishing-analyze-btn"
            onClick={analyzeMessage}
            disabled={loading}
          >
            <Search size={18} />
            {loading ? "Analyzing..." : "Analyze Message"}
          </button>

          {error && <div className="phishing-error">{error}</div>}
        </div>

        <div className="phishing-panel phishing-result-panel">
          <div className="phishing-panel-title">
            <ShieldCheck size={19} />
            <h2>Analysis Results</h2>
          </div>

          {!result && (
            <div className="phishing-empty">
              <ShieldAlert size={42} />
              <h3>Waiting for analysis</h3>
              <p>Submit a message to see its classification and security indicators.</p>
            </div>
          )}

          {result && (
            <div className="phishing-output">
              <div className={`phishing-verdict ${isPhishing ? "danger" : "safe"}`}>
                {isPhishing ? <AlertTriangle size={25} /> : <ShieldCheck size={25} />}
                <div>
                  <span>Predicted Classification</span>
                  <strong>{result.predicted_label || result.result || "Unknown"}</strong>
                </div>
              </div>

              <div className="phishing-score">
                <span>Phishing Score</span>
                <strong>
                  {result.phishing_score !== undefined
                    ? `${(Number(result.phishing_score) * 100).toFixed(1)}%`
                    : "N/A"}
                </strong>
              </div>

              {indicators && (
                <div className="phishing-indicators">
                  {Object.entries(indicators).map(([key, value]) => (
                    <div className="phishing-indicator-group" key={key}>
                      <h4>{key.replaceAll("_", " ")}</h4>
                      {Array.isArray(value) ? (
                        value.length ? (
                          <ul>{value.map((item, index) => <li key={index}>{String(item)}</li>)}</ul>
                        ) : <p>None detected.</p>
                      ) : <p>{String(value)}</p>}
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>
      </div>

      <div className="phishing-disclaimer">
        <AlertTriangle size={16} />
        AI predictions are indicators, not a guarantee. Always verify suspicious messages independently.
      </div>
    </div>
  );
}

