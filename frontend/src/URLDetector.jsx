import { useEffect, useState } from "react";
import { Globe, Search, ShieldCheck, ShieldAlert, AlertTriangle, Link } from "lucide-react";
import "./URLDetector.css";

const API = "http://127.0.0.1:8000/api/security/url";

export default function URLDetector() {
  const [url, setUrl] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [comparison, setComparison] = useState([]);
  const [bestModel, setBestModel] = useState("");
  const [splitStrategy, setSplitStrategy] = useState("");
  const [featuresCount, setFeaturesCount] = useState(0);
  const [comparisonLoading, setComparisonLoading] = useState(true);
  const [comparisonError, setComparisonError] = useState("");

  useEffect(() => {
    const loadComparison = async () => {
      try {
        const response = await fetch(`${API}/models`);
        const data = await response.json();

        if (!response.ok || !data.success) {
          throw new Error(data.detail || "Could not load URL model benchmark.");
        }

        setComparison(data.comparison || []);
        setBestModel(data.best_model || "");
        setSplitStrategy(data.split_strategy || "");
        setFeaturesCount(data.features_count || 0);
      } catch (err) {
        setComparisonError(err.message || "Benchmark unavailable.");
      } finally {
        setComparisonLoading(false);
      }
    };

    loadComparison();
  }, []);

  const analyzeURL = async () => {
    const value = url.trim();
    if (!value) {
      setError("Please enter a URL to analyze.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const normalizedURL = /^https?:\/\//i.test(value)
        ? value
        : `https://${value}`;

      const response = await fetch(`${API}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: normalizedURL })
      });

      const contentType = response.headers.get("content-type") || "";
      let data = null;

      if (contentType.includes("application/json")) {
        try {
          data = await response.json();
        } catch {
          throw new Error("The URL analysis service returned an invalid response.");
        }
      }

      if (!response.ok) {
        throw new Error(data?.detail || "URL analysis failed.");
      }
      if (!data) {
        throw new Error("The URL analysis service returned an invalid response.");
      }

      setResult(data.analysis || data);
    } catch (err) {
      setError(err.message || "Could not connect to the URL analysis service.");
    } finally {
      setLoading(false);
    }
  };

  const label = String(result?.label || result?.result || result?.prediction || "");
  const isMalicious = /malicious|phishing|suspicious|unsafe|high risk/i.test(label);
  const score = Number(result?.risk_score);
  const mlLabel = String(result?.ml_prediction || "Not Available");
  const mlPhishing = Number(result?.ml_phishing_probability);
  const mlLegitimate = Number(result?.ml_legitimate_probability);
  const mlModel = String(result?.ml_model_name || "Unknown");
  const isMLMalicious = mlLabel.toLowerCase() === "phishing";

  return (
    <div className="url-page">
      <div className="url-header">
        <div>
          <span className="url-eyebrow">THREAT INTELLIGENCE MODULE</span>
          <h1>Malicious URL Detection</h1>
          <p>Inspect suspicious links and identify potentially harmful URLs.</p>
        </div>
        <div className="url-header-icon"><Globe size={30} /></div>
      </div>

      <div className="url-layout">
        <section className="url-panel">
          <div className="url-panel-title">
            <Link size={19} />
            <h2>URL Scanner</h2>
          </div>

          <label className="url-label" htmlFor="url-input">Website URL</label>
          <input
            id="url-input"
            className="url-input"
            type="text"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && analyzeURL()}
            placeholder="https://example.com"
          />

          <button className="url-scan-button" onClick={analyzeURL} disabled={loading}>
            <Search size={18} />
            {loading ? "Scanning..." : "Analyze URL"}
          </button>

          {error && <div className="url-error">{error}</div>}

          <div className="url-note">
            <AlertTriangle size={17} />
            <span>Analysis is based on URL characteristics and heuristic indicators. It cannot guarantee that a website is safe.</span>
          </div>
        </section>

        <section className="url-panel url-results">
          <div className="url-panel-title">
            <ShieldCheck size={19} />
            <h2>Security Assessment</h2>
          </div>

          {!result && (
            <div className="url-empty">
              <ShieldAlert size={43} />
              <h3>No scan performed</h3>
              <p>Enter a URL to view its risk assessment and detected indicators.</p>
            </div>
          )}

          {result && (
            <div className="url-result-content">
              <div className={`url-verdict ${isMalicious ? "unsafe" : "safe"}`}>
                {isMalicious ? <ShieldAlert size={27} /> : <ShieldCheck size={27} />}
                <div>
                  <span>Detection Result</span>
                  <strong>{label || "Unknown"}</strong>
                </div>
              </div>

              <div className="url-score">
                <div>
                  <span>Risk Score</span>
                  <strong>{Number.isFinite(score) ? `${score.toFixed(1)} / 100` : "N/A"}</strong>
                </div>
                {Number.isFinite(score) && (
                  <div className="url-score-track">
                    <div className="url-score-fill" style={{ width: `${Math.max(0, Math.min(100, score))}%` }} />
                  </div>
                )}
              </div>
              <div className="url-ai-result">
  <div className="url-panel-title">
    <ShieldCheck size={19} />
    <h2>AI Machine Learning Analysis</h2>
  </div>

  <div className={`url-verdict ${isMLMalicious ? "unsafe" : "safe"}`}>
    {isMLMalicious ? (
      <ShieldAlert size={27} />
    ) : (
      <ShieldCheck size={27} />
    )}

    <div>
      <span>AI Prediction</span>
      <strong>{mlLabel}</strong>
    </div>
  </div>

  <p>Model: {mlModel}</p>

  <div className="url-score">
    <div>
      <span>Phishing Probability</span>
      <strong>
        {Number.isFinite(mlPhishing) ? `${mlPhishing}%` : "N/A"}
      </strong>
    </div>
  </div>

  <div className="url-score">
    <div>
      <span>Legitimate Probability</span>
      <strong>
        {Number.isFinite(mlLegitimate) ? `${mlLegitimate}%` : "N/A"}
      </strong>
    </div>
  </div>
</div>

              <div className="url-indicators">
                <h3>Detected Indicators</h3>
                {Array.isArray(result.reasons) && result.reasons.length > 0 ? (
                  <ul>{result.reasons.map((reason, index) => <li key={index}>{String(reason)}</li>)}</ul>
                ) : (
                  <p>No specific indicators were returned by the analyzer.</p>
                )}
              </div>

              {result.features && (
                <details className="url-features">
                  <summary>Technical Features</summary>
                  <pre>{JSON.stringify(result.features, null, 2)}</pre>
                </details>
              )}
            </div>
          )}
        </section>
      </div>

      <section className="url-benchmark">
        <div className="url-benchmark-header">
          <div>
            <span className="url-eyebrow">MODEL EVALUATION</span>
            <h2>URL Detection Model Benchmark</h2>
            <p>Performance comparison using the same held-out test split.</p>
          </div>
          <span className="url-benchmark-count">
            {comparison.length} Models Evaluated
          </span>
        </div>

        {comparisonLoading ? (
          <p className="url-benchmark-status">Loading model evaluation...</p>
        ) : comparisonError ? (
          <p className="url-benchmark-error">{comparisonError}</p>
        ) : comparison.length === 0 ? (
          <p className="url-benchmark-status">No benchmark results available.</p>
        ) : (
          <>
            <div className="url-benchmark-table-wrap">
              <table className="url-benchmark-table">
                <thead>
                  <tr>
                    <th>Model</th>
                    <th>Accuracy</th>
                    <th>Precision</th>
                    <th>Recall</th>
                    <th>F1 Score</th>
                    <th>ROC-AUC</th>
                  </tr>
                </thead>
                <tbody>
                  {comparison.map((item) => (
                    <tr
                      key={item.model}
                      className={item.model === bestModel ? "best-model-row" : ""}
                    >
                      <td>
                        <div className="url-model-name">
                          <strong>{item.model}</strong>
                          {item.model === bestModel && (
                            <span className="url-best-label">BEST F1</span>
                          )}
                        </div>
                      </td>
                      <td>{(item.accuracy * 100).toFixed(2)}%</td>
                      <td>{(item.precision * 100).toFixed(2)}%</td>
                      <td>{(item.recall * 100).toFixed(2)}%</td>
                      <td className="url-f1-cell">
                        {(item.f1_score * 100).toFixed(2)}%
                      </td>
                      <td>{(item.roc_auc * 100).toFixed(2)}%</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="url-benchmark-meta">
              <span><span>Best model:</span> <strong>{bestModel}</strong></span>
              <span><span>Features:</span> <strong>{featuresCount}</strong></span>
              <span><span>Split:</span> <strong>{splitStrategy}</strong></span>
            </div>
            <p className="url-benchmark-note">
              Metrics are based on the saved model evaluation. Results are dataset-dependent
              and do not guarantee real-world detection accuracy.
            </p>
          </>
        )}
      </section>
    </div>
  );
}
