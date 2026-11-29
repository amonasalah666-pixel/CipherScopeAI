
import { useEffect, useState } from 'react';
import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  LineChart,
  Line,
  CartesianGrid,
  XAxis,
  YAxis,
} from "recharts";

import {
  ShieldCheck,
  LayoutDashboard,
  LockKeyhole,
  BrainCircuit,
  Globe,
  KeyRound,
  FileSearch,
  Settings,
  Activity,
  ShieldAlert,
  Fingerprint,
  ArrowUpRight,
  ChevronDown,
  ScanSearch,
} from "lucide-react";

import "./App.css";
import DashboardOverview from "./DashboardOverview";
import ModernCrypto from "./ModernCrypto";
import Signatures from "./Signatures";
import PasswordSecurity from "./PasswordSecurity";
import PhishingDetector from "./PhishingDetector";
import URLDetector from "./URLDetector";
import Hashing from "./Hashing";
import CryptanalysisLab from "./CryptanalysisLab";
import AIPerformanceLab from "./AIPerformanceLab";

const navigation = [
  { label: "Dashboard", icon: LayoutDashboard, active: true },
  { label: "Classical Cryptography", icon: LockKeyhole },
  { label: "Cryptanalysis Lab", icon: ScanSearch },
  { label: "Modern Cryptography", icon: KeyRound },
  { label: "AI Phishing Detector", icon: BrainCircuit },
  { label: "AI Performance Lab", icon: Activity },
  { label: "Malicious URL Detection", icon: Globe },
  { label: "Password Security", icon: Fingerprint },
  { label: "Hashing & Signatures", icon: FileSearch },
];

function App() {
  const [activePage, setActivePage] = useState("Dashboard");
  const [backendStatus, setBackendStatus] = useState("Checking...");
  const [aiStatus, setAiStatus] = useState("Checking...");
  const [cryptoText, setCryptoText] = useState("");
  const [cryptoShift, setCryptoShift] = useState(3);
  const [multiplicativeKey, setMultiplicativeKey] = useState(5);
  const [cryptoAlgorithm, setCryptoAlgorithm] = useState("caesar");
  const [cryptoKey, setCryptoKey] = useState("LEMON");
  const [affineA, setAffineA] = useState(7);
  const [affineB, setAffineB] = useState(3);
  const [hillKey, setHillKey] = useState("3,3,2,5");
  const [railCount, setRailCount] = useState(3);
  const [cryptoOperation, setCryptoOperation] = useState("encrypt");
  const [cryptoResult, setCryptoResult] = useState("");
  const [cryptoError, setCryptoError] = useState("");
  const [cryptoLoading, setCryptoLoading] = useState(false);
  const [recentActivity, setRecentActivity] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("cipherScopeRecentActivity") || "[]");
    } catch {
      return [];
    }
  });

  const [usageCounts, setUsageCounts] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("cipherScopeUsageCounts") || "{}");
    } catch {
      return {};
    }
  });

  const [usageHistory, setUsageHistory] = useState(() => {
    try {
      const version = localStorage.getItem("cipherScopeUsageHistoryVersion");

      if (version !== "2") {
        localStorage.setItem("cipherScopeUsageHistoryVersion", "2");
        localStorage.setItem("cipherScopeUsageHistory", "[]");
        return [];
      }

      return JSON.parse(
        localStorage.getItem("cipherScopeUsageHistory") || "[]"
      );
    } catch {
      return [];
    }
  });
const usageCategories = [
    "Classical Cryptography",
    "Modern Cryptography",
    "AI Phishing Detector",
    "Malicious URL Detection",
    "Password Security",
    "Hashing & Signatures",
    "Security Tools",
  ];

  const maxUsage = Math.max(
    1,
    ...usageCategories.map((category) => usageCounts[category] || 0)
  );
  const totalOperations = Object.values(usageCounts).reduce(
    (sum, count) => sum + count,
    0
  );

  const mostUsedTool = usageCategories
    .map((category) => ({
      name: category,
      value: usageCounts[category] || 0,
    }))
    .sort((a, b) => b.value - a.value)[0];

  const pieData = usageCategories
    .map((category) => ({
      name: category,
      value: usageCounts[category] || 0,
    }))
    .filter((item) => item.value > 0);

  const chartColors = [
    "#3b82f6",
    "#14b8a6",
    "#a78bfa",
    "#f59e0b",
    "#ec4899",
    "#06b6d4",
    "#64748b",
  ];

  const activityByDay = Array.from({ length: 7 }, (_, index) => {
    const date = new Date();
    date.setHours(0, 0, 0, 0);
    date.setDate(date.getDate() - (6 - index));

    const nextDate = new Date(date);
    nextDate.setDate(nextDate.getDate() + 1);

    const count = usageHistory.filter((item) => {
      const itemDate = new Date(item.time);
      return itemDate >= date && itemDate < nextDate;
    }).length;

    return {
      day: date.toLocaleDateString("en-US", { weekday: "short" }),
      operations: count,
    };
  });
  const addActivity = (title, category) => {
    setUsageCounts((previous) => {
      const updated = {
        ...previous,
        [category]: (previous[category] || 0) + 1,
      };

      try {
        localStorage.setItem("cipherScopeUsageCounts", JSON.stringify(updated));
      } catch (error) {
        console.error("Could not save usage statistics:", error);
      }

      return updated;
    });
    const entry = {
      id: Date.now() + Math.random(),
      title,
      category,
      time: new Date().toISOString(),
    };

    setUsageHistory((previous) => {
      const updated = [...previous, entry].slice(-10000);
      try {
        localStorage.setItem(
          "cipherScopeUsageHistory",
          JSON.stringify(updated)
        );
      } catch (error) {
        console.error("Could not save usage history:", error);
      }
      return updated;
    });
    setRecentActivity((previous) => {
      const updated = [entry, ...previous].slice(0, 6);
      try {
        localStorage.setItem("cipherScopeRecentActivity", JSON.stringify(updated));
      } catch (error) {
        console.error("Could not save activity:", error);
      }
      return updated;
    });
  };

  useEffect(() => {
    const handleActivity = (event) => {
      const { title, category } = event.detail || {};
      if (title && category) addActivity(title, category);
    };

    window.addEventListener("cipherScopeActivity", handleActivity);

    const originalFetch = window.fetch.bind(window);

    window.fetch = async (...args) => {
      const response = await originalFetch(...args);

      try {
        const requestUrl = typeof args[0] === "string" ? args[0] : args[0]?.url;
        const url = new URL(requestUrl, window.location.origin);
        const method = (args[1]?.method || "GET").toUpperCase();

        if (
          url.origin === "http://127.0.0.1:8000" &&
          response.ok &&
          method !== "GET" &&
          !/health|\/$/.test(url.pathname)
        ) {
          const path = url.pathname.toLowerCase();
const segments = path.split("/").filter(Boolean);

const formatTitle = (value) =>
  value
    .split("-")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ");

let title = "Security Operation";
let category = "Security Tools";

if (path.startsWith("/api/classical/")) {
  title = formatTitle(segments[2]);
  category = "Classical Cryptography";
}
else if (path.startsWith("/api/modern/")) {
  const section = segments[2];
  const action = segments[3];

  if (section === "signatures") {
    title = `${formatTitle(segments[3])} ${formatTitle(segments[4])}`.trim();
    category = "Hashing & Signatures";
  } else if (section === "hash") {
    title = `${formatTitle(segments[3])} Hash`;
    category = "Hashing & Signatures";
  } else if (section === "password") {
    title = `Password ${formatTitle(segments[3])}`;
    category = "Password Security";
  } else if (section === "ecdh") {
    title = `ECDH ${formatTitle(action)}`;
    category = "Modern Cryptography";
  } else {
    title = `${formatTitle(section)} ${formatTitle(action || "Operation")}`;
    category = "Modern Cryptography";
  }
}
else if (path.startsWith("/api/security/phishing/")) {
  title = "Phishing Analysis";
  category = "AI Phishing Detector";
}
else if (path.startsWith("/api/security/url/")) {
  title = "URL Analysis";
  category = "Malicious URL Detection";
}

window.dispatchEvent(
  new CustomEvent("cipherScopeActivity", {
    detail: { title, category }
  })
);
        }
      } catch (error) {
        console.error("Activity tracking error:", error);
      }

      return response;
    };

    return () => {
      window.removeEventListener("cipherScopeActivity", handleActivity);
      window.fetch = originalFetch;
    };
  }, []);

  useEffect(() => {
    let cancelled = false;

    async function checkBackend() {
      try {
        const response = await fetch("http://127.0.0.1:8000/");
        const data = await response.json();

        if (!response.ok || data.status !== "online") {
          throw new Error("Backend unavailable");
        }

        if (!cancelled) setBackendStatus("Online");
      } catch {
        if (!cancelled) setBackendStatus("Offline");
      }
    }

    async function checkAI() {
      try {
        const response = await fetch(
          "http://127.0.0.1:8000/api/security/phishing/health"
        );
        const data = await response.json();

        if (
          !response.ok ||
          data.success !== true ||
          data.available !== true
        ) {
          throw new Error("AI detector unavailable");
        }

        if (!cancelled) setAiStatus("Online");
      } catch {
        if (!cancelled) setAiStatus("Offline");
      }
    }

    checkBackend();
    checkAI();

    return () => {
      cancelled = true;
    };
  }, []);

  const handleCrypto = async () => {
    setCryptoResult("");
    setCryptoError("");

    if (!cryptoText.trim()) {
      setCryptoError("Please enter text to process.");
      return;
    }

    if (["vigenere", "playfair"].includes(cryptoAlgorithm) && !cryptoKey.trim()) {
      setCryptoError("Please enter a valid key.");
      return;
    }

    if (cryptoAlgorithm === "multiplicative") {
      const validKeys = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25];
      if (!validKeys.includes(Number(multiplicativeKey))) {
        setCryptoError("Invalid key. Choose a value coprime with 26: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, or 25.");
        return;
      }
    }

    setCryptoLoading(true);

    try {
      const endpoints = {
        caesar: "caesar",
        additive: "additive",
        multiplicative: "multiplicative",
        vigenere: "vigenere",
        playfair: "playfair",
        affine: "affine",
        hill: "hill",
        "rail-fence": "rail-fence",
        "brute-force": "brute-force",
        "frequency-analysis": "frequency-analysis"
      };

      const payload = { text: cryptoText };

      if (["caesar", "additive"].includes(cryptoAlgorithm)) {
        payload.shift = Number(cryptoShift);
        if (cryptoAlgorithm === "additive") {
          payload.key = Number(cryptoShift);
          delete payload.shift;
        }
        payload.operation = cryptoOperation;
      } else if (cryptoAlgorithm === "multiplicative") {
        payload.key = Number(multiplicativeKey);
        payload.operation = cryptoOperation;
      } else if (["vigenere", "playfair"].includes(cryptoAlgorithm)) {
        payload.key = cryptoKey;
        payload.operation = cryptoOperation;
      } else if (cryptoAlgorithm === "affine") {
        payload.a = Number(affineA);
        payload.b = Number(affineB);
        payload.operation = cryptoOperation;
      } else if (cryptoAlgorithm === "hill") {
        payload.key = hillKey.split(",").map(value => Number(value.trim()));
        payload.operation = cryptoOperation;
      } else if (cryptoAlgorithm === "rail-fence") {
        payload.rails = Number(railCount);
        payload.operation = cryptoOperation;
      }

      const response = await fetch(
        `http://127.0.0.1:8000/api/classical/${endpoints[cryptoAlgorithm]}`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Request failed");
      }

      if (cryptoAlgorithm === "brute-force") {
        setCryptoResult(
          data.results.map(item => `Key ${item.key}: ${item.text}`).join("\n")
        );
      } else if (cryptoAlgorithm === "frequency-analysis") {
        setCryptoResult(
          Object.entries(data.frequencies)
            .filter(([, value]) => value.count > 0)
            .map(([letter, value]) =>
              `${letter}: ${value.count} occurrences (${value.percentage}%)`
            )
            .join("\n")
        );
      } else {
        setCryptoResult(data.result);
      }
    } catch (error) {
      setCryptoError(error.message || "Could not connect to the backend.");
    } finally {
      setCryptoLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon"><ShieldCheck size={25} /></div>
          <div>
            <h2>CipherScope<span> AI</span></h2>
            <p>SECURITY PLATFORM</p>
          </div>
        </div>

        <div className="nav-label">WORKSPACE</div>
        <nav className="navigation">
          {navigation.map((item) => {
            const Icon = item.icon;
            return (
              <button
                className={`nav-item ${activePage === item.label ? "active" : ""}`}
                key={item.label}
                onClick={() => setActivePage(item.label)}
              >
                <Icon size={18} />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>

        <div className="sidebar-bottom">
          <button
            className={`nav-item ${activePage === "Settings" ? "active" : ""}`}
            onClick={() => setActivePage("Settings")}
          >
            <Settings size={18} />
            <span>Settings</span>
          </button>

          <div className="system-status">
            <span className="status-dot"></span>
            <div>
              <strong>System Operational</strong>
              <small>All services running</small>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> {activePage}
          </div>

          <div className="topbar-actions">
            <div className="profile">
              <div className="avatar">CS</div>
              <div className="profile-info">
                <strong>Security Analyst</strong>
                <small>Administrator</small>
              </div>
              <ChevronDown size={16} />
            </div>
          </div>
        </header>

        <section className="dashboard">
          <div className="welcome-row">
            <div>
              <div className="eyebrow"><span></span> CIPHERSCOPE AI | SECURITY PLATFORM</div>
              <h1>{activePage === "Dashboard" ? "Security Dashboard" : activePage}</h1>
              <p>A unified workspace for cryptographic operations and AI-powered threat detection.</p>
            </div>
            <div className="date-label"><Activity size={16} /> Live Dashboard</div>
          </div>
          {activePage === "Dashboard" && (
            <DashboardOverview
              totalOperations={totalOperations}
              mostUsedTool={mostUsedTool}
              pieData={pieData}
              chartColors={chartColors}
              activityByDay={activityByDay}
              recentActivity={recentActivity}
              setActivePage={setActivePage}
            />
          )}


          {activePage === "All Security Tools" && (
            <div className="classical-workspace">
              <section className="panel tools-panel">
                <div className="panel-heading">
                  <div>
                    <h3>All Security Tools</h3>
                    <p>Choose a security module to open</p>
                  </div>
                  <button className="text-button" onClick={() => setActivePage("Dashboard")}>
                    Back to Dashboard
                  </button>
                </div>

                <div className="tool-list">
                  {[
                    { label: "Dashboard", description: "Return to the security dashboard", icon: LayoutDashboard, color: "green" },
                    { label: "Classical Cryptography", description: "Caesar, Vigenere, Playfair, Affine, Hill and more", icon: LockKeyhole, color: "blue" },
                    { label: "Modern Cryptography", description: "Modern encryption and key exchange tools", icon: KeyRound, color: "blue" },
                    { label: "AI Phishing Detector", description: "Analyze suspicious email content", icon: BrainCircuit, color: "purple" },
                    { label: "Malicious URL Detection", description: "Inspect potentially harmful links", icon: Globe, color: "green" },
                    { label: "Password Security", description: "Evaluate password strength", icon: Fingerprint, color: "orange" },
                    { label: "Hashing & Signatures", description: "Generate hashes and verify digital signatures", icon: FileSearch, color: "blue" },
                  ].map((tool) => {
                    const Icon = tool.icon;
                    return (
                      <button
                        type="button"
                        className="tool-row"
                        key={tool.label}
                        onClick={() => setActivePage(tool.label)}
                        style={{ width: "100%", border: 0, textAlign: "left", color: "inherit", font: "inherit", cursor: "pointer", background: "transparent" }}
                      >
                        <div className={`tool-icon ${tool.color}`}><Icon /></div>
                        <div className="tool-copy">
                          <strong>{tool.label}</strong>
                          <small>{tool.description}</small>
                        </div>
                        <ArrowUpRight className="tool-arrow" size={17} />
                      </button>
                    );
                  })}
                </div>
              </section>
            </div>
          )}

          {activePage === "Classical Cryptography" && (
            <div className="classical-workspace">
              <div className="panel crypto-panel">
                <div className="panel-heading">
                  <div>
                    <h3>
                      {{
                        caesar: "Caesar Cipher",
                        additive: "Additive Cipher",
                        multiplicative: "Multiplicative Cipher",
                        vigenere: "Vigenere Cipher",
                        playfair: "Playfair Cipher",
                        affine: "Affine Cipher",
                        hill: "Hill Cipher",
                        "rail-fence": "Rail Fence Cipher",
                        "brute-force": "Caesar Brute Force",
                        "frequency-analysis": "Frequency Analysis"
                      }[cryptoAlgorithm]}
                    </h3>
                    <p>Classical cryptography laboratory</p>
                  </div>
                  <div className="crypto-status"><span></span> API Connected</div>
                </div>

                <div className="crypto-form">
                  <label htmlFor="crypto-algorithm">Select Algorithm</label>
                  <select
                    id="crypto-algorithm"
                    className="crypto-input"
                    value={cryptoAlgorithm}
                    onChange={(e) => {
                      setCryptoAlgorithm(e.target.value);
                      setCryptoResult("");
                      setCryptoError("");
                    }}
                  >
                    <option value="caesar">Caesar Cipher</option>
                    <option value="additive">Additive Cipher</option>
                    <option value="multiplicative">Multiplicative Cipher</option>
                    <option value="vigenere">Vigenere Cipher</option>
                    <option value="playfair">Playfair Cipher</option>
                    <option value="affine">Affine Cipher</option>
                    <option value="hill">Hill Cipher</option>
                    <option value="rail-fence">Rail Fence Cipher</option>
                    <option value="brute-force">Caesar Brute Force</option>
                    <option value="frequency-analysis">Frequency Analysis</option>
                  </select>

                  {!["brute-force", "frequency-analysis"].includes(cryptoAlgorithm) && (
                    <>
                      <label>Operation</label>
                      <div className="operation-switch">
                        <button
                          className={cryptoOperation === "encrypt" ? "operation-active" : ""}
                          onClick={() => {
                            setCryptoOperation("encrypt");
                            setCryptoResult("");
                            setCryptoError("");
                          }}
                        >
                          Encrypt
                        </button>
                        <button
                          className={cryptoOperation === "decrypt" ? "operation-active" : ""}
                          onClick={() => {
                            setCryptoOperation("decrypt");
                            setCryptoResult("");
                            setCryptoError("");
                          }}
                        >
                          Decrypt
                        </button>
                      </div>
                    </>
                  )}

                  <label htmlFor="crypto-text">Input Text</label>
                  <textarea
                    id="crypto-text"
                    className="crypto-textarea"
                    value={cryptoText}
                    onChange={(e) => setCryptoText(e.target.value)}
                    placeholder="Enter your message here..."
                    rows={5}
                  />

                  {["caesar", "additive"].includes(cryptoAlgorithm) && (
                    <>
                      <label htmlFor="crypto-shift">
                        {cryptoAlgorithm === "additive" ? "Additive Key (k)" : "Shift Key"}
                      </label>
                      <input
                        className="crypto-input"
                        id="crypto-shift"
                        type="number"
                        value={cryptoShift}
                        onChange={(e) => setCryptoShift(e.target.value)}
                      />
                    </>
                  )}

                  {cryptoAlgorithm === "multiplicative" && (
                    <>
                      <label htmlFor="multiplicative-key">Multiplicative Key (a)</label>
                      <input
                        className="crypto-input"
                        id="multiplicative-key"
                        type="number"
                        min="1"
                        max="25"
                        value={multiplicativeKey}
                        onChange={(e) => setMultiplicativeKey(e.target.value)}
                      />
                      <small className="crypto-hint">Valid keys: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25.</small>
                    </>
                  )}

                  {["vigenere", "playfair"].includes(cryptoAlgorithm) && (
                    <>
                      <label htmlFor="crypto-key">Text Key</label>
                      <input
                        className="crypto-input"
                        id="crypto-key"
                        type="text"
                        value={cryptoKey}
                        onChange={(e) => setCryptoKey(e.target.value)}
                        placeholder="Enter English letters"
                      />
                    </>
                  )}

                  {cryptoAlgorithm === "affine" && (
                    <div className="crypto-key-grid">
                      <div>
                        <label htmlFor="affine-a">Multiplicative Key (a)</label>
                        <input
                          className="crypto-input"
                          id="affine-a"
                          type="number"
                          value={affineA}
                          onChange={(e) => setAffineA(e.target.value)}
                        />
                      </div>
                      <div>
                        <label htmlFor="affine-b">Additive Key (b)</label>
                        <input
                          className="crypto-input"
                          id="affine-b"
                          type="number"
                          value={affineB}
                          onChange={(e) => setAffineB(e.target.value)}
                        />
                      </div>
                    </div>
                  )}

                  {cryptoAlgorithm === "hill" && (
                    <>
                      <label htmlFor="hill-key">2 × 2 Matrix Key</label>
                      <input
                        className="crypto-input"
                        id="hill-key"
                        type="text"
                        value={hillKey}
                        onChange={(e) => setHillKey(e.target.value)}
                        placeholder="Example: 3,3,2,5"
                      />
                      <small className="crypto-hint">Enter four numbers separated by commas.</small>
                    </>
                  )}

                  {cryptoAlgorithm === "rail-fence" && (
                    <>
                      <label htmlFor="rail-count">Number of Rails</label>
                      <input
                        className="crypto-input"
                        id="rail-count"
                        type="number"
                        min="2"
                        value={railCount}
                        onChange={(e) => setRailCount(e.target.value)}
                      />
                    </>
                  )}

                  <button
                    className="crypto-submit"
                    onClick={handleCrypto}
                    disabled={cryptoLoading}
                  >
                    {cryptoLoading
                      ? "Processing..."
                      : cryptoAlgorithm === "brute-force"
                        ? "Run Brute Force"
                        : cryptoAlgorithm === "frequency-analysis"
                          ? "Analyze Frequencies"
                          : cryptoOperation === "encrypt"
                            ? "Encrypt Message"
                            : "Decrypt Message"}
                  </button>

                  {cryptoError && <div className="crypto-error">{cryptoError}</div>}

                  {cryptoResult && (
                    <div className="crypto-result">
                      <div className="result-heading">
                        <strong>Analysis Result</strong>
                        <button onClick={() => navigator.clipboard.writeText(cryptoResult)}>
                          Copy Result
                        </button>
                      </div>
                      <pre>{cryptoResult}</pre>
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}

          {activePage === "Hashing & Signatures" && (
            <div className="classical-workspace">
              <section className="panel modern-panel">
                <div className="panel-heading">
                  <div>
                    <h3>SHA-256 Hashing</h3>
                    <p>Generate secure cryptographic message digests</p>
                  </div>
                  <Fingerprint size={20} className="muted-icon" />
                </div>
                <Hashing />
              </section>

              <section className="panel modern-panel">
                <div className="panel-heading">
                  <div>
                    <h3>Digital Signatures</h3>
                    <p>RSA-PSS, ECDSA and Ed25519 signing and verification</p>
                  </div>
                  <ShieldCheck size={20} className="muted-icon" />
                </div>
                <Signatures />
              </section>
            </div>
          )}

          {activePage === "Cryptanalysis Lab" && <CryptanalysisLab />}
          {activePage === "Modern Cryptography" && <ModernCrypto />}
          {activePage === "Password Security" && <PasswordSecurity />}
          {activePage === "AI Phishing Detector" && <PhishingDetector />}
          {activePage === "AI Performance Lab" && <AIPerformanceLab />}
          {activePage === "Malicious URL Detection" && <URLDetector />}

          {activePage === "Settings" && (
            <div className="classical-workspace">
              <section className="panel modern-panel">
                <div className="panel-heading">
                  <div>
                    <h3>System Settings</h3>
                    <p>Manage your CipherScope AI system status</p>
                  </div>
                  <Settings size={20} className="muted-icon" />
                </div>

                <div className="health-item">
                  <span>Frontend</span>
                  <strong><i></i> Online</strong>
                </div>

                <div className="health-item">
                  <span>Backend API</span>
                  <strong className={backendStatus === "Online" ? "" : "pending"}>
                    {backendStatus === "Online" && <i></i>}
                    {backendStatus}
                  </strong>
                </div>

                <div className="health-item">
                  <span>AI Models</span>
                  <strong className={aiStatus === "Online" ? "" : "pending"}>
                    {aiStatus === "Online" && <i></i>}
                    {aiStatus}
                  </strong>
                </div>

                <div className="health-item">
                  <span>Platform</span>
                  <strong><i></i> Operational</strong>
                </div>

                <div className="health-note">
                  System information is monitored through live API health checks.
                </div>
              </section>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
