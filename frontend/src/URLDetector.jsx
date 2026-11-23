import { useState } from "react";
import { Globe, Search, ShieldCheck, ShieldAlert, AlertTriangle, Link } from "lucide-react";
import "./URLDetector.css";

const API = "http://127.0.0.1:8000/api/security/url";

export default function URLDetector() {
  const [url, setUrl] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeURL = async () => {
    if (!url.trim()) {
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
        body: JSON.stringify({ url: url.trim() })
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "URL analysis failed.");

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
    </div>
  );
}

