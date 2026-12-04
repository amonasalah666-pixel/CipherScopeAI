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
      const response = await fetch(`${API}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: value })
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
  const assessmentStatus = result?.assessment_status || "safe";
  const isMalicious = assessmentStatus === "unsafe";
  const hasConflictingSignals = assessmentStatus === "conflict";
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
              <div className={`url-verdict ${isMalicious ? "unsafe" : hasConflictingSignals ? "uncertain" : "safe"}`}>
                {isMalicious || hasConflictingSignals ? <ShieldAlert size={27} /> : <ShieldCheck size={27} />}
                <div>
                  <span>Detection Result</span>
                  <strong>{label || "Unknown"}</strong>
                </div>
              </div>

              <div className="url-score">
                <div>
                  <span>Rule-based Risk Score</span>
                  <strong>{Number.isFinite(score) ? `${score.toFixed(1)} / 100` : "N/A"}</strong>
                </div>
                {Number.isFinite(score) && (
                  <div className="url-score-track">
                    <div className="url-score-fill" style={{ width: `${Math.max(0, Math.min(100, score))}%` }} />
                  </div>
                )}
              </div>
              {hasConflictingSignals && (
                <p className="url-assessment-note" role="status">
                  {result.registered_domain && result.assessment_label?.startsWith("Recognized domain")
                    ? `The URL-pattern model flagged ${result.registered_domain}, a recognized provider domain. This may be a false positive; still verify the final destination and page.`
                    : "The URL rules and pattern-based model disagree. Verify the registered domain, redirects, and page before proceeding."}
                </p>
              )}
              {isMalicious && result.signals_disagree && (
                <p className="url-assessment-note" role="status">
                  The URL safety rules detected a suspicious host pattern that the
                  URL-pattern model did not flag. Treat the rule warning seriously
                  and verify the destination independently.
                </p>
              )}
              <div className="url-ai-result">
  <div className="url-panel-title">
    <ShieldCheck size={19} />
    <h2>URL Pattern Model Signal</h2>
  </div>

  <div className={`url-verdict ${isMLMalicious ? "unsafe" : "safe"}`}>
    {isMLMalicious ? (
      <ShieldAlert size={27} />
    ) : (
      <ShieldCheck size={27} />
    )}

    <div>
      <span>Raw model prediction (experimental)</span>
      <strong>{mlLabel}</strong>
    </div>
  </div>

  <p>Model: {mlModel}</p>

  <div className="url-score">
    <div>
      <span>Raw phishing model score</span>
      <strong>
        {Number.isFinite(mlPhishing) ? `${mlPhishing}%` : "N/A"}
      </strong>
    </div>
  </div>
  <p className="url-model-disclaimer">
    Model scores are not calibrated probabilities and do not check domain reputation,
    page content, or redirect destinations.
  </p>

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
            <p>Test metrics after model selection on a separate validation split.</p>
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
              <p className="url-table-scroll-hint">Swipe horizontally to see all benchmark metrics.</p>
              <table className="url-benchmark-table">
                <thead>
                  <tr>
                    <th>Model</th>
                    <th>Accuracy</th>
                    <th>Precision</th>
                    <th>Recall</th>
                    <th>F1 Score</th>
                    <th>Validation F1</th>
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
                            <span className="url-best-label">SELECTED BY VAL F1</span>
                          )}
                        </div>
                      </td>
                      <td>{(item.accuracy * 100).toFixed(2)}%</td>
                      <td>{(item.precision * 100).toFixed(2)}%</td>
                      <td>{(item.recall * 100).toFixed(2)}%</td>
                      <td className="url-f1-cell">
                        {(item.f1_score * 100).toFixed(2)}%
                      </td>
                      <td>{(item.validation_f1_score * 100).toFixed(2)}%</td>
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
              The selected model is chosen by Validation F1. Metrics use the
              untouched grouped test split. Results are dataset-dependent and
              do not guarantee real-world detection accuracy.
            </p>
          </>
        )}
      </section>
    </div>
  );
}
