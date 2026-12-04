import { useState } from "react";
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis,
  CartesianGrid, Tooltip
} from "recharts";
import {
  BrainCircuit, ShieldCheck, Globe, Activity,
  RefreshCw, AlertTriangle, Award
} from "lucide-react";
import "./AIPerformanceLab.css";

const API = "http://127.0.0.1:8000/api/security";

function MetricTable({ title, rows, type }) {
  const isPhishing = type === "phishing";

  const metrics = isPhishing
    ? [
        ["Accuracy", "Accuracy"],
        ["Precision", "Precision"],
        ["Recall", "Recall"],
        ["F1 Score", "F1 Score"],
        ["Validation F1", "Validation F1 Score"]
      ]
    : [
        ["Accuracy", "accuracy"],
        ["Precision", "precision"],
        ["Recall", "recall"],
        ["F1 Score", "f1_score"],
        ["Validation F1", "validation_f1_score"],
        ["ROC AUC", "roc_auc"]
      ];

  const getValue = (row, key) => {
    const value = Number(row[key]);
    return Number.isFinite(value) ? `${(value * 100).toFixed(2)}%` : "—";
  };

  const modelName = (row) =>
    row.Model || row.model || row.name || "Model";

  const validationScore = (row) =>
    Number(row[isPhishing ? "Validation F1 Score" : "validation_f1_score"]) || 0;

  const best = rows.find((row) => row.Selected ?? row.selected) ||
    [...rows].sort((a, b) => validationScore(b) - validationScore(a))[0];
  const bestScoreKey = isPhishing ? "Validation F1 Score" : "validation_f1_score";

  return (
    <section className="aipl-panel">
      <div className="aipl-panel-heading">
        <div>
          <span className="aipl-kicker">MODEL BENCHMARK</span>
          <h3>{title}</h3>
        </div>
        <span className="aipl-count">{rows.length} models</span>
      </div>

      {best && (
        <div className="aipl-best">
          <Award size={19} />
          <div>
            <small>SELECTED BY VALIDATION F1</small>
            <strong>{modelName(best)}</strong>
          </div>
          <b>{getValue(best, bestScoreKey)}</b>
        </div>
      )}

      <div className="aipl-table-wrap">
        <p className="aipl-table-scroll-hint">Swipe horizontally to see all benchmark metrics.</p>
        <table className="aipl-table">
          <thead>
            <tr>
              <th>Model</th>
              {metrics.map(([label]) => <th key={label}>{label}</th>)}
            </tr>
          </thead>
          <tbody>
            {rows.map((row, index) => (
              <tr key={`${modelName(row)}-${index}`}>
                <td>{modelName(row)}</td>
                {metrics.map(([, key]) => (
                  <td key={key}>{getValue(row, key)}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}

function PerformanceChart({ title, rows, type }) {
  const data = rows.map((row) => ({
    model: row.Model || row.model || row.name || "Model",
    accuracy: Number(row[type === "phishing" ? "Accuracy" : "accuracy"]) * 100 || 0,
    f1: Number(row[type === "phishing" ? "F1 Score" : "f1_score"]) * 100 || 0
  }));

  return (
    <section className="aipl-panel">
      <div className="aipl-panel-heading">
        <div>
          <span className="aipl-kicker">VISUAL ANALYSIS</span>
          <h3>{title}</h3>
        </div>
        <Activity size={19} />
      </div>
      <div className="aipl-chart">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 12, right: 12, left: 0, bottom: 8 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#273448" />
            <XAxis dataKey="model" stroke="#9aa9bc" tick={{ fontSize: 11 }} />
            <YAxis domain={[0, 100]} stroke="#9aa9bc" tick={{ fontSize: 11 }} />
            <Tooltip
              formatter={(value) => `${Number(value).toFixed(2)}%`}
              contentStyle={{ background: "#111c2c", border: "1px solid #34445a", borderRadius: 8 }}
            />
            <Bar dataKey="accuracy" name="Accuracy" fill="#35b8c5" radius={[5, 5, 0, 0]} />
            <Bar dataKey="f1" name="F1 Score" fill="#9276e8" radius={[5, 5, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}

export default function AIPerformanceLab() {
  const [phishing, setPhishing] = useState([]);
  const [urls, setUrls] = useState([]);
  const [urlInfo, setUrlInfo] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const loadData = async () => {
    try {
      const [phishingResponse, urlResponse] = await Promise.all([
        fetch(`${API}/phishing/models`),
        fetch(`${API}/url/models`)
      ]);

      const [phishingData, urlData] = await Promise.all([
        phishingResponse.json(),
        urlResponse.json()
      ]);

      if (!phishingResponse.ok || !phishingData.success) {
        throw new Error("Could not load phishing model benchmarks.");
      }

      if (!urlResponse.ok || !urlData.success) {
        throw new Error("Could not load URL model benchmarks.");
      }

      setPhishing(phishingData.comparison || []);
      setUrls(urlData.comparison || []);
      setUrlInfo(urlData);
    } catch (err) {
      setError(err.message || "Could not connect to the AI service.");
    } finally {
      setLoading(false);
    }
  };

  const refreshData = () => {
    setLoading(true);
    setError("");
    loadData();
  };

  const totalModels = phishing.length + urls.length;

  return (
    <div className="aipl-workspace">
      <section className="aipl-hero">
        <div className="aipl-hero-icon"><BrainCircuit size={27} /></div>
        <div className="aipl-hero-copy">
          <span>AI MODEL INTELLIGENCE</span>
          <h2>AI Performance Lab</h2>
          <p>Evaluate, compare and understand the performance of your threat detection models.</p>
        </div>
        <button className="aipl-refresh" onClick={refreshData} disabled={loading}>
          <RefreshCw size={16} />
          {loading ? "Evaluating..." : totalModels ? "Refresh Results" : "Run Benchmark"}
        </button>
      </section>

      {error && (
        <div className="aipl-error">
          <AlertTriangle size={18} /> {error}
          <button onClick={refreshData}>Try again</button>
        </div>
      )}

      {loading ? (
        <div className="aipl-loading"><RefreshCw size={22} /> Evaluating model benchmarks...</div>
      ) : (
        <>
          <div className="aipl-stats">
            <div className="aipl-stat">
              <BrainCircuit size={21} />
              <span>Evaluated models</span>
              <strong>{totalModels}</strong>
            </div>
            <div className="aipl-stat">
              <ShieldCheck size={21} />
              <span>Phishing models</span>
              <strong>{phishing.length}</strong>
            </div>
            <div className="aipl-stat">
              <Globe size={21} />
              <span>URL models</span>
              <strong>{urls.length}</strong>
            </div>
          </div>

          {phishing.length > 0 && (
            <>
              <MetricTable title="Email Phishing Detection" rows={phishing} type="phishing" />
              <PerformanceChart title="Phishing Model Comparison" rows={phishing} type="phishing" />
            </>
          )}

          {urls.length > 0 && (
            <>
              <MetricTable title="Malicious URL Detection" rows={urls} type="url" />
              <PerformanceChart title="URL Model Comparison" rows={urls} type="url" />
              {urlInfo && (
                <section className="aipl-info">
                  <h3>URL Model Configuration</h3>
                  <p><strong>Selected model:</strong> {urlInfo.best_model || "Not available"}</p>
                  <p><strong>Feature count:</strong> {urlInfo.features_count ?? "Not available"}</p>
                  <p><strong>Validation strategy:</strong> {urlInfo.split_strategy || "Not available"}</p>
                </section>
              )}
            </>
          )}

          {totalModels === 0 && !error && (
            <div className="aipl-info">
              Run the benchmark when you want to compare model performance.
            </div>
          )}

          <div className="aipl-note">
            <strong>How to read these results</strong>
            <p>Models are selected by validation F1; displayed performance metrics use the untouched test split. Phishing messages used interactively come from a separate 12,000-message training sample. The corpus is primarily English and has no source grouping or independent external validation.</p>
          </div>
        </>
      )}
    </div>
  );
}


