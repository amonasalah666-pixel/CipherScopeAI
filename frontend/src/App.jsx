import { useEffect, useState } from 'react';

import {
  ShieldCheck,
  LayoutDashboard,
  LockKeyhole,
  BrainCircuit,
  Globe,
  KeyRound,
  FileSearch,
  Settings,
  Bell,
  Search,
  Activity,
  ShieldAlert,
  Fingerprint,
  ArrowUpRight,
  ChevronDown,
} from "lucide-react";

import "./App.css";
import ModernCrypto from "./ModernCrypto";
import Signatures from "./Signatures";
import PasswordSecurity from "./PasswordSecurity";
import PhishingDetector from "./PhishingDetector";
import URLDetector from "./URLDetector";
import Hashing from "./Hashing";

const navigation = [
  { label: "Overview", icon: LayoutDashboard, active: true },
  { label: "Classical Cryptography", icon: LockKeyhole },
  { label: "Modern Cryptography", icon: KeyRound },
  { label: "AI Phishing Detector", icon: BrainCircuit },
  { label: "Malicious URL Detection", icon: Globe },
  { label: "Password Security", icon: Fingerprint },
  { label: "Hashing & Signatures", icon: FileSearch },
];

function App() {
  const [activePage, setActivePage] = useState("Overview");
  const [backendStatus, setBackendStatus] = useState("Checking...");
  const [aiStatus, setAiStatus] = useState("Checking...");
  const [cryptoText, setCryptoText] = useState("");
  const [cryptoShift, setCryptoShift] = useState(3);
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

    setCryptoLoading(true);

    try {
      const endpoints = {
        caesar: "caesar",
        vigenere: "vigenere",
        playfair: "playfair",
        affine: "affine",
        hill: "hill",
        "rail-fence": "rail-fence",
        "brute-force": "brute-force",
        "frequency-analysis": "frequency-analysis"
      };

      const payload = { text: cryptoText };

      if (cryptoAlgorithm === "caesar") {
        payload.shift = Number(cryptoShift);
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
          <button className="nav-item">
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
          <div className="breadcrumb">Workspace <span>/</span> Overview</div>
          <div className="topbar-actions">
            <button className="icon-button"><Search size={19} /></button>
            <button className="icon-button notification">
              <Bell size={19} />
              <i></i>
            </button>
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
              <div className="eyebrow"><span></span> SECURITY CONTROL CENTER</div>
              <h1>{activePage === "Overview" ? "Security Overview" : activePage}</h1>
              <p>Monitor your cryptographic tools and AI-powered security systems.</p>
            </div>
            <div className="date-label"><Activity size={16} /> Live Dashboard</div>
          </div>

          {activePage === "Overview" && (
          <>
          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-top">
                <span>Security Status</span>
                <div className="stat-icon green"><ShieldCheck size={20} /></div>
              </div>
              <h2>Protected</h2>
              <div className="stat-foot"><span className="live-dot"></span> Platform status</div>
            </div>

            <div className="stat-card">
              <div className="stat-top">
                <span>Crypto Algorithms</span>
                <div className="stat-icon blue"><LockKeyhole size={20} /></div>
              </div>
              <h2>15+</h2>
              <div className="stat-foot">Classical & modern tools</div>
            </div>

            <div className="stat-card">
              <div className="stat-top">
                <span>AI Security Modules</span>
                <div className="stat-icon purple"><BrainCircuit size={20} /></div>
              </div>
              <h2>02</h2>
              <div className="stat-foot">Intelligent detection tools</div>
            </div>

            <div className="stat-card">
              <div className="stat-top">
                <span>Security Modules</span>
                <div className="stat-icon orange"><ShieldAlert size={20} /></div>
              </div>
              <h2>Active</h2>
              <div className="stat-foot">Ready for analysis</div>
            </div>
          </div>

          <div className="content-grid">
            <section className="panel tools-panel">
              <div className="panel-heading">
                <div>
                  <h3>Security Workspace</h3>
                  <p>Access your security tools</p>
                </div>
                <button className="text-button">View all <ArrowUpRight size={15} /></button>
              </div>

              <div className="tool-list">
                <div className="tool-row">
                  <div className="tool-icon blue"><LockKeyhole /></div>
                  <div className="tool-copy"><strong>Cryptography Suite</strong><small>Encrypt, decrypt and explore algorithms</small></div>
                  <ArrowUpRight className="tool-arrow" size={17} />
                </div>
                <div className="tool-row">
                  <div className="tool-icon purple"><BrainCircuit /></div>
                  <div className="tool-copy"><strong>AI Phishing Detection</strong><small>Analyze suspicious email content</small></div>
                  <ArrowUpRight className="tool-arrow" size={17} />
                </div>
                <div className="tool-row">
                  <div className="tool-icon green"><Globe /></div>
                  <div className="tool-copy"><strong>Malicious URL Scanner</strong><small>Inspect potentially harmful links</small></div>
                  <ArrowUpRight className="tool-arrow" size={17} />
                </div>
                <div className="tool-row">
                  <div className="tool-icon orange"><Fingerprint /></div>
                  <div className="tool-copy"><strong>Password Security</strong><small>Evaluate password strength</small></div>
                  <ArrowUpRight className="tool-arrow" size={17} />
                </div>
              </div>
            </section>

            <section className="panel status-panel">
              <div className="panel-heading">
                <div><h3>System Health</h3><p>Application components</p></div>
                <Activity size={19} className="muted-icon" />
              </div>
              <div className="health-score">
                <div className="health-ring"><ShieldCheck size={30} /></div>
                <h2>Operational</h2>
                <p>Core interface is running</p>
              </div>
              <div className="health-item"><span>Frontend</span><strong><i></i> Online</strong></div>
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
              <div className="health-note">Backend and AI model availability are checked through live API endpoints.</div>
            </section>
          </div>

          <footer className="footer">
            <span>© 2026 CipherScope AI</span>
            <span>Built for security awareness & analysis</span>
          </footer>
          </>
          )}

          {activePage === "Classical Cryptography" && (
            <div className="classical-workspace">
              <div className="panel crypto-panel">
                <div className="panel-heading">
                  <div>
                    <h3>
                      {{
                        caesar: "Caesar Cipher",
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

                  {cryptoAlgorithm === "caesar" && (
                    <>
                      <label htmlFor="crypto-shift">Shift Key</label>
                      <input
                        className="crypto-input"
                        id="crypto-shift"
                        type="number"
                        value={cryptoShift}
                        onChange={(e) => setCryptoShift(e.target.value)}
                      />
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
                      <label htmlFor="hill-key">2 ? 2 Matrix Key</label>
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

          {activePage === "Modern Cryptography" && <ModernCrypto />}
          {activePage === "Password Security" && <PasswordSecurity />}
          {activePage === "AI Phishing Detector" && <PhishingDetector />}
          {activePage === "Malicious URL Detection" && <URLDetector />}
        </section>
      </main>
    </div>
  );
}

export default App;




