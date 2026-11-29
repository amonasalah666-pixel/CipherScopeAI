import { useState } from "react";
import {
  KeyRound,
  LockKeyhole,
  UnlockKeyhole,
  Copy,
  RefreshCw,
  ShieldCheck,
} from "lucide-react";

const API = "http://127.0.0.1:8000/api/modern/rsa";

export default function RSASection() {
  const [publicKey, setPublicKey] = useState("");
  const [privateKey, setPrivateKey] = useState("");
  const [message, setMessage] = useState("");
  const [ciphertext, setCiphertext] = useState("");
  const [result, setResult] = useState("");
  const [operation, setOperation] = useState("encrypt");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function request(endpoint, body = {}) {
    const response = await fetch(`${API}/${endpoint}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    let data;

    try {
      data = await response.json();
    } catch {
      throw new Error("The server returned an invalid response.");
    }

    if (!response.ok) {
      const detail = data?.detail;
      const message =
        typeof detail === "string"
          ? detail
          : detail
            ? JSON.stringify(detail)
            : "RSA operation failed.";

      throw new Error(message);
    }

    return data;
  }

  async function generateKeys() {
    setLoading(true);
    setError("");
    setResult("");

    try {
      const data = await request("generate-keys");
      setPublicKey(data.public_key);
      setPrivateKey(data.private_key);
      setCiphertext("");
      setResult("RSA key pair generated successfully.");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function processMessage() {
    setLoading(true);
    setError("");
    setResult("");

    try {
      if (operation === "encrypt") {
        if (!publicKey.trim() || !message.trim()) {
          throw new Error("Enter a message and generate or provide a public key.");
        }

        const data = await request("encrypt", {
          text: message,
          public_key: publicKey,
        });

        setCiphertext(data.ciphertext);
        setResult(data.ciphertext);
      } else {
        if (!privateKey.trim() || !ciphertext.trim()) {
          throw new Error("Enter ciphertext and provide the private key.");
        }

        const data = await request("decrypt", {
          ciphertext,
          private_key: privateKey,
        });

        setMessage(data.result);
        setResult(data.result);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function copyText(value) {
    if (!value) return;
    try {
      await navigator.clipboard.writeText(value);
    } catch {
      setError("Could not copy to clipboard.");
    }
  }

  return (
    <div className="rsa-workspace">
      <div className="rsa-heading">
        <div className="rsa-heading-icon"><KeyRound size={23} /></div>
        <div>
          <h3>RSA Encryption</h3>
          <p>Asymmetric cryptography using public and private key pairs</p>
        </div>
      </div>

      <div className="rsa-key-actions">
        <button className="rsa-primary" onClick={generateKeys} disabled={loading}>
          <RefreshCw size={16} />
          {loading ? "Processing..." : "Generate RSA Key Pair"}
        </button>
        <span className="rsa-key-status">
          <ShieldCheck size={15} />
          {publicKey && privateKey ? "Key pair generated" : "No keys generated"}
        </span>
      </div>

      <div className="rsa-keys-grid">
        <div className="rsa-field">
          <div className="rsa-label-row">
            <label>Public Key</label>
            <button onClick={() => copyText(publicKey)} disabled={!publicKey}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <textarea
            value={publicKey}
            onChange={(e) => setPublicKey(e.target.value)}
            placeholder="Generate or paste your public key..."
            rows={7}
          />
          <small>Used for encryption. Safe to share.</small>
        </div>

        <div className="rsa-field">
          <div className="rsa-label-row">
            <label>Private Key</label>
            <button onClick={() => copyText(privateKey)} disabled={!privateKey}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <textarea
            value={privateKey}
            onChange={(e) => setPrivateKey(e.target.value)}
            placeholder="Your private key will appear here..."
            rows={7}
          />
          <small>Keep this key secret and secure.</small>
        </div>
      </div>

      <div className="rsa-panel">
        <div className="rsa-tabs">
          <button
            className={operation === "encrypt" ? "active" : ""}
            onClick={() => { setOperation("encrypt"); setError(""); setResult(""); }}
          >
            <LockKeyhole size={15} /> Encrypt
          </button>
          <button
            className={operation === "decrypt" ? "active" : ""}
            onClick={() => { setOperation("decrypt"); setError(""); setResult(""); }}
          >
            <UnlockKeyhole size={15} /> Decrypt
          </button>
        </div>

        {operation === "encrypt" ? (
          <div className="rsa-field">
            <label>Plaintext Message</label>
            <textarea
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Enter the message you want to encrypt..."
              rows={4}
            />
          </div>
        ) : (
          <div className="rsa-field">
            <label>Encrypted Ciphertext</label>
            <textarea
              value={ciphertext}
              onChange={(e) => setCiphertext(e.target.value)}
              placeholder="Paste the encrypted ciphertext..."
              rows={4}
            />
          </div>
        )}

        <button className="rsa-primary rsa-process" onClick={processMessage} disabled={loading}>
          {operation === "encrypt" ? <LockKeyhole size={16} /> : <UnlockKeyhole size={16} />}
          {loading ? "Processing..." : operation === "encrypt" ? "Encrypt Message" : "Decrypt Message"}
        </button>
      </div>

      {error && <div className="rsa-error">{error}</div>}

      {result && (
        <div className="rsa-result">
          <div className="rsa-label-row">
            <strong>Operation Result</strong>
            <button onClick={() => copyText(result)}><Copy size={13} /> Copy</button>
          </div>
          <pre>{result}</pre>
        </div>
      )}

      <div className="rsa-warning">
        <ShieldCheck size={17} />
        <span>
          RSA is intended for small messages. This educational implementation
          uses the backend's configured RSA padding. Never expose your private key.
        </span>
      </div>
    </div>
  );
}
import './RSASection.css';


