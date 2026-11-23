import { useState } from "react";
import {KeyRound,
  Lock,
  Unlock,
  Copy,
  RefreshCw,
  ShieldCheck,
  AlertTriangle, ArrowUpRight } from "lucide-react";

import "./ModernCrypto.css";
import RSASection from "./RSASection";
import ElGamalSection from "./ElGamalSection";
import ECDHSection from "./ECDHSection";

const API = "http://127.0.0.1:8000/api/modern";

const algorithms = [
  { value: "aes", label: "AES-256-GCM", description: "Authenticated encryption" },
  { value: "chacha20", label: "ChaCha20-Poly1305", description: "Modern authenticated encryption" },
  { value: "des", label: "DES", description: "Legacy educational algorithm" }
];

export default function ModernCrypto() {
  const [algorithm, setAlgorithm] = useState("aes");
  const [activeTool, setActiveTool] = useState("aes");
  const [operation, setOperation] = useState("encrypt");
  const [message, setMessage] = useState("");
  const [key, setKey] = useState("");
  const [encryptedData, setEncryptedData] = useState(null);
  const [result, setResult] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const request = async (endpoint, payload = {}) => {
    const response = await fetch(`${API}/${algorithm}/${endpoint}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Request failed");
    }

    return data;
  };

  const generateKey = async () => {
    setLoading(true);
    setError("");
    setResult("");

    try {
      const data = await request("generate-key");
      setKey(data.key);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const processMessage = async () => {
    setError("");
    setResult("");

    if (!key.trim()) {
      setError("Generate or enter a key first.");
      return;
    }

    if (operation === "encrypt" && !message.trim()) {
      setError("Enter a message to encrypt.");
      return;
    }

    if (operation === "decrypt" && !encryptedData) {
      setError("Enter encrypted data first.");
      return;
    }

    setLoading(true);

    try {
      if (operation === "encrypt") {
        const data = await request("encrypt", {
          text: message,
          key
        });

        setEncryptedData(data.encrypted_data);
        setResult(JSON.stringify(data.encrypted_data, null, 2));
      } else {
        const data = await request("decrypt", {
          key,
          encrypted_data: encryptedData
        });

        setResult(data.result);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const copyResult = async () => {
    if (result) {
      await navigator.clipboard.writeText(result);
    }
  };

  return (
    <div className="modern-workspace">
      <div className="modern-intro">
        <div className="modern-intro-icon">
          <ShieldCheck size={25} />
        </div>
        <div>
          <h2>Modern Encryption Laboratory</h2>
          <p>Explore authenticated encryption algorithms and secure data handling.</p>
        </div>
      </div>


      <div className="modern-tools-grid">
        {[
          { id: "aes", name: "AES-256-GCM", type: "Symmetric", detail: "Authenticated encryption", icon: Lock },
          { id: "chacha20", name: "ChaCha20-Poly1305", type: "Symmetric", detail: "High-performance authenticated encryption", icon: RefreshCw },
          { id: "des", name: "DES", type: "Legacy", detail: "Legacy block cipher - educational use only", icon: Lock },
          { id: "rsa", name: "RSA", type: "Asymmetric", detail: "Public-key encryption", icon: Lock },
          { id: "elgamal", name: "ElGamal", type: "Asymmetric", detail: "Discrete-logarithm encryption", icon: ShieldCheck },
          { id: "ecdh", name: "ECDH", type: "Key Exchange", detail: "Elliptic-curve shared secret", icon: Lock }
        ].map((tool) => (
          <button
            key={tool.id}
            type="button"
            className={`modern-tool-card ${activeTool === tool.id ? "selected" : ""}`}
            onClick={() => {
              setActiveTool(tool.id);
              if (["aes", "chacha20", "des"].includes(tool.id)) {
                setAlgorithm(tool.id);
              }
            }}
          >
            <span className="modern-tool-icon"><tool.icon size={22} /></span>
            <span className="modern-tool-info">
              <strong>{tool.name}</strong>
              <small>{tool.type}</small>
              <span>{tool.detail}</span>
            </span>
            <span className="modern-tool-arrow"><ArrowUpRight size={17} /></span>
          </button>
        ))}
      </div>

      {["aes", "chacha20", "des"].includes(activeTool) && (
        <div className="modern-grid">
          <section className="panel modern-panel">
            <div className="panel-heading">
              <div>
                <h3>{algorithms.find(item => item.value === activeTool)?.label} Configuration</h3>
                <p>{algorithms.find(item => item.value === activeTool)?.description}</p>
              </div>
              <KeyRound size={20} className="muted-icon" />
            </div>

            <div className="modern-form">
              <label htmlFor="modern-algorithm">Encryption Algorithm</label>
              <select
                id="modern-algorithm"
                className="crypto-input"
                value={activeTool}
                onChange={(e) => {
                  setActiveTool(e.target.value);
                  setAlgorithm(e.target.value);
                  setEncryptedData(null);
                  setResult("");
                  setError("");
                  setMessage("");
                  setKey("");
                }}
              >
                {algorithms.map((item) => (
                  <option key={item.value} value={item.value}>{item.label}</option>
                ))}
              </select>

              {activeTool === "des" && (
                <div className="modern-warning">
                  <AlertTriangle size={17} />
                  DES is obsolete and insecure. Use it for educational demonstration only.
                </div>
              )}

              <label>Operation</label>
              <div className="operation-switch">
                <button
                  className={operation === "encrypt" ? "operation-active" : ""}
                  onClick={() => {
                    setOperation("encrypt");
                    setResult("");
                    setError("");
                  }}
                >
                  <Lock size={15} /> Encrypt
                </button>
                <button
                  className={operation === "decrypt" ? "operation-active" : ""}
                  onClick={() => {
                    setOperation("decrypt");
                    setResult("");
                    setError("");
                  }}
                >
                  <Unlock size={15} /> Decrypt
                </button>
              </div>

              <div className="modern-key-heading">
                <label htmlFor="modern-key">Secret Key (Base64)</label>
                <button className="modern-generate" onClick={generateKey} disabled={loading}>
                  <RefreshCw size={14} /> Generate Key
                </button>
              </div>

              <textarea
                id="modern-key"
                className="crypto-textarea modern-key-area"
                value={key}
                onChange={(e) => setKey(e.target.value)}
                placeholder="Generate a key or paste an existing Base64 key..."
                rows={3}
              />

              <label htmlFor="modern-message">
                {operation === "encrypt" ? "Plaintext Message" : "Encrypted Data (JSON)"}
              </label>
              <textarea
                id="modern-message"
                className="crypto-textarea"
                value={message}
                onChange={(e) => {
                  setMessage(e.target.value);
                  if (operation === "decrypt") {
                    try {
                      setEncryptedData(JSON.parse(e.target.value));
                    } catch {
                      setEncryptedData(null);
                    }
                  }
                }}
                placeholder={operation === "encrypt" ? "Enter your message..." : 'Paste encrypted JSON: {"nonce":"...","ciphertext":"..."}'}
                rows={5}
              />

              <button className="crypto-submit modern-submit" onClick={processMessage} disabled={loading}>
                {loading ? "Processing..." : operation === "encrypt" ? "Encrypt Message" : "Decrypt Message"}
              </button>
              {error && <div className="crypto-error">{error}</div>}
            </div>
          </section>

          <section className="panel modern-result-panel">
            <div className="panel-heading">
              <div><h3>Operation Result</h3><p>Cryptographic output</p></div>
              <ShieldCheck size={20} className="muted-icon" />
            </div>
            <div className="modern-result-content">
              {result ? (
                <>
                  <div className="modern-result-success"><ShieldCheck size={17} /> Operation completed</div>
                  <pre>{result}</pre>
                  <button className="modern-copy" onClick={copyResult}><Copy size={15} /> Copy Result</button>
                </>
              ) : (
                <div className="modern-empty">
                  <KeyRound size={35} />
                  <strong>Awaiting Operation</strong>
                  <p>Your encryption or decryption result will appear here.</p>
                </div>
              )}
            </div>
            <div className="modern-security-note">
              <ShieldCheck size={17} />
              <span>Keep your secret key private. Anyone with the key can decrypt your data.</span>
            </div>
          </section>
        </div>
      )}

      {activeTool === "rsa" && (
        <section className="panel modern-panel">
          <div className="panel-heading">
            <div><h3>RSA Asymmetric Encryption</h3><p>Public-key encryption and private-key decryption</p></div>
            <KeyRound size={20} className="muted-icon" />
          </div>
          <RSASection />
        </section>
      )}

      {activeTool === "elgamal" && (
        <section className="panel modern-panel">
          <div className="panel-heading">
            <div><h3>ElGamal Encryption</h3><p>Public-key encryption using discrete logarithms</p></div>
            <KeyRound size={20} className="muted-icon" />
          </div>
          <ElGamalSection />
        </section>
      )}

      {activeTool === "ecdh" && (
        <section className="panel modern-panel">
          <div className="panel-heading">
            <div><h3>ECDH Key Exchange</h3><p>Derive a shared secret using elliptic curves</p></div>
            <KeyRound size={20} className="muted-icon" />
          </div>
          <ECDHSection />
        </section>
      )}

    </div>
  );
}
