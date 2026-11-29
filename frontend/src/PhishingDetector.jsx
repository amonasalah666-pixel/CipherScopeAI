import { useEffect, useState } from "react";
import {
  BrainCircuit,
  Search,
  ShieldAlert,
  ShieldCheck,
  AlertTriangle
} from "lucide-react";

import "./PhishingDetector.css";

const API = "http://127.0.0.1:8000/api/security/phishing";

export default function PhishingDetector() {
  const [message, setMessage] = useState("");
  const [model, setModel] = useState("Linear SVM");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [comparison, setComparison] = useState([]);
  const [comparisonLoading, setComparisonLoading] = useState(true);
  const [comparisonError, setComparisonError] = useState("");

  useEffect(() => {
    const loadComparison = async () => {
      try {
        const response = await fetch(`${API}/models`);
        const data = await response.json();

        if (!response.ok || !data.success) {
          throw new Error(data.detail || "Could not load model benchmark.");
        }

        setComparison(data.comparison || []);
      } catch (err) {
        setComparisonError(err.message || "Benchmark unavailable.");
      } finally {
        setComparisonLoading(false);
      }
    };

    loadComparison();
  }, []);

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

      setResult({ ...(data.analysis || data), model: data.model || model });
    } catch (err) {
      setError(
        err.message || "Could not connect to the analysis service."
      );
    } finally {
      setLoading(false);
    }
  };

  const explanation = result?.explanation;
  const bestModel = comparison.length
    ? [...comparison].sort((a, b) => b["F1 Score"] - a["F1 Score"])[0]?.Model
    : "";

  const indicators =
    explanation && typeof explanation === "object"
      ? explanation
      : null;

  const isPhishing = String(
    result?.predicted_label || result?.result || ""
  ).toLowerCase().includes("phish");

  // Safely render strings, arrays, and nested objects
  const renderIndicatorValue = (value) => {
    if (Array.isArray(value)) {
      return value.length ? (
        <ul>
          {value.map((item, index) => (
            <li key={index}>
              {renderIndicatorValue(item)}
            </li>
          ))}
        </ul>
      ) : (
        <p>None detected.</p>
      );
    }

    if (value !== null && typeof value === "object") {
      return (
        <ul>
          {Object.entries(value).map(([key, item]) => (
            <li key={key}>
              <strong>{key.replaceAll("_", " ")}: </strong>
              {renderIndicatorValue(item)}
            </li>
          ))}
        </ul>
      );
    }

    if (typeof value === "boolean") {
      return <>{value ? "Yes" : "No"}</>;
    }

    return <>{String(value ?? "N/A")}</>;
  };

  return (
    <div className="phishing-page">

      <div className="phishing-header">
        <div>
          <span className="phishing-eyebrow">
            AI SECURITY MODULE
          </span>

          <h1>AI Phishing Detector</h1>

          <p>
            Analyze suspicious messages using machine learning.
          </p>
        </div>

        <div className="phishing-header-icon">
          <BrainCircuit size={30} />
        </div>
      </div>

      <div className="phishing-workspace">

        {/* Message Analysis */}
        <div className="phishing-panel">

          <div className="phishing-panel-title">
            <Search size={19} />
            <h2>Message Analysis</h2>
          </div>

          <label className="phishing-label">
            Message to analyze
          </label>

          <textarea
            className="phishing-textarea"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Paste an email, SMS, or suspicious message here..."
            rows={8}
          />

          <label className="phishing-label">
            Machine Learning Model
          </label>

          <select
            className="phishing-select"
            value={model}
            onChange={(e) => setModel(e.target.value)}
          >
            <option value="Linear SVM">Linear SVM</option>
            <option value="Logistic Regression">
              Logistic Regression
            </option>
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

          {error && (
            <div className="phishing-error">
              {error}
            </div>
          )}

        </div>

        {/* Analysis Results */}
        <div className="phishing-panel phishing-result-panel">

          <div className="phishing-panel-title">
            <ShieldCheck size={19} />
            <h2>Analysis Results</h2>
          </div>

          {!result && (
            <div className="phishing-empty">
              <ShieldAlert size={42} />

              <h3>Waiting for analysis</h3>

              <p>
                Submit a message to see its classification
                and security indicators.
              </p>
            </div>
          )}

          {result && (
            <div className="phishing-output">

              {/* Prediction */}
              <div
                className={`phishing-verdict ${
                  isPhishing ? "danger" : "safe"
                }`}
              >
                {isPhishing ? (
                  <AlertTriangle size={25} />
                ) : (
                  <ShieldCheck size={25} />
                )}

                <div>
                  <span>Predicted Classification</span>

                  <strong>
                    {result.predicted_label ||
                      result.result ||
                      "Unknown"}
                  </strong>
                </div>
              </div>

              <div className="phishing-model-info">
                <span>Analysis Model</span>
                <strong>{result.model || "Unknown"}</strong>
              </div>

              {/* Phishing Score */}
              <div className="phishing-score">
                <span>Phishing Score</span>

                <strong>
                  {result.phishing_score !== undefined &&
                  result.phishing_score !== null &&
                  Number.isFinite(Number(result.phishing_score))
                    ? `${(Number(result.phishing_score) * 100).toFixed(1)}%`
                    : "N/A"}
                </strong>
              </div>

              <p className="phishing-score-note">
                This is a model-dependent score, not a calibrated probability.
              </p>

              {/* Security Indicators */}
              {indicators && (
                <div className="phishing-indicators">

                  {Object.entries(indicators).map(([key, value]) => (
                    <div
                      className="phishing-indicator-group"
                      key={key}
                    >
                      <h4>
                        {key.replaceAll("_", " ")}
                      </h4>

                      {renderIndicatorValue(value)}
                    </div>
                  ))}

                </div>
              )}

            </div>
          )}

        </div>
      </div>

      <section className="phishing-benchmark">
        <div className="phishing-benchmark-header">
          <div>
            <span className="phishing-eyebrow">MODEL EVALUATION</span>
            <h2>Model Performance Benchmark</h2>
            <p>Compare machine learning models on the same test dataset.</p>
          </div>
          <div className="phishing-benchmark-count">
            {comparison.length} Models Evaluated
          </div>
        </div>

        {comparisonLoading ? (
          <p className="phishing-benchmark-status">Loading model evaluation...</p>
        ) : comparisonError ? (
          <p className="phishing-benchmark-error">{comparisonError}</p>
        ) : comparison.length === 0 ? (
          <p className="phishing-benchmark-status">No benchmark results available.</p>
        ) : (
          <>
            <div className="phishing-benchmark-table-wrap">
              <table className="phishing-benchmark-table">
                <thead>
                  <tr>
                    <th>Model</th>
                    <th>Accuracy</th>
                    <th>Precision</th>
                    <th>Recall</th>
                    <th>F1 Score</th>
                    <th>False Positives</th>
                    <th>False Negatives</th>
                  </tr>
                </thead>
                <tbody>
                  {comparison.map((item) => (
                    <tr
                      key={item.Model}
                      className={item.Model === bestModel ? "best-model-row" : ""}
                    >
                      <td>
                        <strong>{item.Model}</strong>
                        {item.Model === bestModel && (
                          <span className="phishing-best-label">BEST F1</span>
                        )}
                      </td>
                      <td>{(item.Accuracy * 100).toFixed(2)}%</td>
                      <td>{(item.Precision * 100).toFixed(2)}%</td>
                      <td>{(item.Recall * 100).toFixed(2)}%</td>
                      <td className="phishing-f1-cell">
                        {(item["F1 Score"] * 100).toFixed(2)}%
                      </td>
                      <td>{item["False Positive"] ?? item["False Positives"] ?? "N/A"}</td>
                      <td>{item["False Negative"] ?? item["False Negatives"] ?? "N/A"}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="phishing-benchmark-note">
              Best model is selected by F1 Score. All metrics are calculated
              from the held-out test dataset.
            </p>
          </>
        )}
      </section>
      <div className="phishing-disclaimer">
        <AlertTriangle size={16} />

        AI predictions are indicators, not a guarantee.
        Always verify suspicious messages independently.
      </div>

    </div>
  );
}

