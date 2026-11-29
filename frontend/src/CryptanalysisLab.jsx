import { useState } from "react";
import { Search, BrainCircuit, KeyRound, Activity, AlertCircle, CheckCircle2 } from "lucide-react";
import "./CryptanalysisLab.css";

const API_URL = "http://127.0.0.1:8000/api/classical/cryptanalysis";

const algorithms = [
  { value: "caesar", label: "Caesar Cipher" },
  { value: "rail_fence", label: "Rail Fence Cipher" },
  { value: "vigenere", label: "Vigenère Cipher" },
];

export default function CryptanalysisLab() {
  const [algorithm, setAlgorithm] = useState("caesar");
  const [ciphertext, setCiphertext] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const analyzeCiphertext = async () => {
    if (!ciphertext.trim()) return;

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          text: ciphertext,
          algorithm,
        }),
      });

      const data = await response.json();

      if (!response.ok || data.error) {
        throw new Error(data.detail || data.error || "Cryptanalysis request failed.");
      }

      setResult(data);
    } catch (err) {
      setError(err.message || "Unable to connect to the analysis engine.");
    } finally {
      setLoading(false);
    }
  };

  const best = result?.best_candidate;
  const candidates = result?.candidates || [];

  return (
    <main className="cryptanalysis-page">
      <header className="cryptanalysis-header">
        <div>
          <div className="cryptanalysis-eyebrow">
            <span className="status-dot" /> CLASSICAL CRYPTOGRAPHY / INTELLIGENCE
          </div>
          <h1>Cryptanalysis Lab</h1>
          <p>Recover hidden messages through statistical analysis and automated cipher attacks.</p>
        </div>
        <div className="analysis-engine-badge">
          <BrainCircuit size={18} />
          <span>Analysis Engine</span>
          <strong>READY</strong>
        </div>
      </header>

      <section className="analysis-intro">
        <div className="intro-icon"><Activity size={23} /></div>
        <div>
          <h3>Automated Cipher Analysis</h3>
          <p>
            Analyze ciphertext without knowing the original key. The engine tests possible
            keys and ranks decrypted candidates using English language patterns.
          </p>
        </div>
      </section>

      <section className="analysis-workspace">
        <div className="analysis-panel">
          <div className="analysis-panel-heading">
            <div>
              <span className="section-kicker">01 / INPUT</span>
              <h2>Configure Analysis</h2>
            </div>
            <KeyRound size={21} />
          </div>

          <label htmlFor="cipher-algorithm">Encryption Algorithm</label>
          <select
            id="cipher-algorithm"
            value={algorithm}
            onChange={(event) => {
              setAlgorithm(event.target.value);
              setResult(null);
              setError("");
            }}
          >
            {algorithms.map((item) => (
              <option key={item.value} value={item.value}>{item.label}</option>
            ))}
          </select>

          <label htmlFor="ciphertext-input">Ciphertext</label>
          <textarea
            id="ciphertext-input"
            value={ciphertext}
            onChange={(event) => setCiphertext(event.target.value)}
            placeholder="Paste the encrypted message here..."
            rows={8}
            maxLength={10000}
          />
          <div className="input-meta">
            <span>English ciphertext</span>
            <span>{ciphertext.length.toLocaleString()} / 10,000</span>
          </div>

          {algorithm === "vigenere" && (
            <div className="analysis-note">
              <AlertCircle size={16} />
              <span>Vigenère analysis works best with longer ciphertexts (at least 20 letters). Short messages may produce unreliable results.</span>
            </div>
          )}

          <button
            className="run-analysis-button"
            onClick={analyzeCiphertext}
            disabled={!ciphertext.trim() || loading}
          >
            {loading ? (
              <><Activity size={18} className="analysis-spin" /> Analyzing ciphertext...</>
            ) : (
              <><Search size={18} /> Run Cryptanalysis</>
            )}
          </button>

          <p className="analysis-disclaimer">
            Supports classical Caesar, Rail Fence and Vigenère ciphers only.
          </p>
        </div>

        <div className="analysis-results">
          <div className="analysis-panel-heading">
            <div>
              <span className="section-kicker">02 / INTELLIGENCE</span>
              <h2>Analysis Results</h2>
            </div>
            <Activity size={21} />
          </div>

          {!result && !loading && !error && (
            <div className="analysis-empty">
              <div className="empty-orbit"><Search size={30} /></div>
              <h3>Awaiting Ciphertext</h3>
              <p>Submit an encrypted message to start the automated analysis process.</p>
            </div>
          )}

          {loading && (
            <div className="analysis-empty">
              <div className="empty-orbit"><Activity size={30} className="analysis-spin" /></div>
              <h3>Analyzing Patterns</h3>
              <p>Testing possible keys and evaluating English language patterns...</p>
            </div>
          )}

          {error && (
            <div className="analysis-error">
              <AlertCircle size={20} />
              <div><strong>Analysis Failed</strong><p>{error}</p></div>
            </div>
          )}

          {result && best && (
            <>
              <div className="recovery-success">
                <CheckCircle2 size={18} />
                <span>Best candidate identified</span>
              </div>

              <div className="best-candidate">
                <div className="candidate-topline">
                  <span>RECOVERED PLAINTEXT</span>
                  <span className="candidate-score">Score: {best.score}</span>
                </div>
                <p className="recovered-text">{best.text}</p>
                <div className="candidate-key">
                  <span>Estimated key</span>
                  <strong>{best.key ?? "Not available"}</strong>
                </div>
              </div>

              <div className="method-card">
                <span className="section-kicker">ANALYSIS METHOD</span>
                <h3>{result.method || "Statistical cryptanalysis"}</h3>
                <p>{result.algorithm || algorithm}</p>
              </div>

              {result.steps?.length > 0 && (
                <div className="analysis-steps">
                  <h3>Analysis Process</h3>
                  {result.steps.map((step, index) => (
                    <div className="analysis-step" key={index}>
                      <span>{String(index + 1).padStart(2, "0")}</span>
                      <p>{typeof step === "string" ? step : JSON.stringify(step)}</p>
                    </div>
                  ))}
                </div>
              )}
            </>
          )}
        </div>
      </section>

      {result && candidates.length > 0 && (
        <section className="analysis-panel candidates-panel">
          <div className="analysis-panel-heading">
            <div>
              <span className="section-kicker">03 / COMPARISON</span>
              <h2>Alternative Candidates</h2>
            </div>
            <span className="candidate-count">{candidates.length} candidates</span>
          </div>
          <div className="candidate-list">
            {candidates.slice(0, 8).map((candidate, index) => (
              <article className={`alternative-candidate ${index === 0 ? "top-ranked" : ""}`} key={index}>
                <div className="alternative-rank">#{index + 1}</div>
                <div className="alternative-content">
                  <div className="alternative-meta">
                    <strong>Key: {candidate.key ?? "N/A"}</strong>
                    <span>Score: {candidate.score}</span>
                  </div>
                  <p>{candidate.text}</p>
                </div>
              </article>
            ))}
          </div>
        </section>
      )}
    </main>
  );
}
