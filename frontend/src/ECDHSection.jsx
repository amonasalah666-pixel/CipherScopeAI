import { useState } from "react";
import {
  KeyRound,
  RefreshCw,
  Copy,
  ShieldCheck,
  GitBranch,
  LockKeyhole,
} from "lucide-react";

const API = "http://127.0.0.1:8000/api/modern/ecdh";

export default function ECDHSection() {
  const [publicKey, setPublicKey] = useState("");
  const [privateKey, setPrivateKey] = useState("");
  const [peerPublicKey, setPeerPublicKey] = useState("");
  const [sharedKey, setSharedKey] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  async function request(endpoint, body = {}) {
    const response = await fetch(`${API}/${endpoint}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "ECDH operation failed.");
    }

    return data;
  }

  async function generateKeys() {
    setLoading(true);
    setError("");
    setSuccess("");
    setSharedKey("");

    try {
      const data = await request("generate-keys");
      setPublicKey(data.public_key);
      setPrivateKey(data.private_key);
      setSuccess("Your ECDH key pair was generated successfully.");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function deriveSharedKey() {
    setLoading(true);
    setError("");
    setSuccess("");
    setSharedKey("");

    try {
      if (!privateKey.trim() || !peerPublicKey.trim()) {
        throw new Error("Provide your private key and the other party's public key.");
      }

      const data = await request("derive", {
        private_key: privateKey,
        peer_public_key: peerPublicKey,
      });

      setSharedKey(data.shared_key);
      setSuccess("Shared secret derived successfully.");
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
    <div className="ecdh-workspace">
      <div className="ecdh-intro">
        <div className="ecdh-icon"><GitBranch size={23} /></div>
        <div>
          <h3>ECDH Key Exchange</h3>
          <p>Establish a shared secret between two parties using elliptic-curve cryptography</p>
        </div>
      </div>

      <div className="ecdh-info">
        <ShieldCheck size={17} />
        <span>
          Each party keeps its private key secret and shares only its public key.
          Both parties can independently derive the same shared secret.
        </span>
      </div>

      <button
        className="ecdh-primary"
        onClick={generateKeys}
        disabled={loading}
      >
        <RefreshCw size={15} />
        {loading ? "Processing..." : "Generate My Key Pair"}
      </button>

      <div className="ecdh-key-grid">
        <div className="ecdh-field">
          <div className="ecdh-label">
            <label>My Public Key</label>
            <button onClick={() => copyText(publicKey)} disabled={!publicKey}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <textarea
            value={publicKey}
            onChange={(e) => setPublicKey(e.target.value)}
            placeholder="Your public key will appear here..."
            rows={5}
          />
          <small>This key can be shared with the other party.</small>
        </div>

        <div className="ecdh-field">
          <div className="ecdh-label">
            <label>My Private Key</label>
            <button onClick={() => copyText(privateKey)} disabled={!privateKey}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <textarea
            value={privateKey}
            onChange={(e) => setPrivateKey(e.target.value)}
            placeholder="Your private key will appear here..."
            rows={5}
          />
          <small>Never share your private key.</small>
        </div>
      </div>

      <div className="ecdh-peer-panel">
        <div className="ecdh-section-title">
          <KeyRound size={17} />
          <strong>Other Party's Public Key</strong>
        </div>

        <div className="ecdh-field">
          <textarea
            value={peerPublicKey}
            onChange={(e) => setPeerPublicKey(e.target.value)}
            placeholder="Paste the public key received from the other party..."
            rows={5}
          />
        </div>

        <button
          className="ecdh-primary ecdh-derive"
          onClick={deriveSharedKey}
          disabled={loading}
        >
          <LockKeyhole size={15} />
          {loading ? "Deriving..." : "Derive Shared Secret"}
        </button>
      </div>

      {error && <div className="ecdh-error">{error}</div>}
      {success && <div className="ecdh-success"><ShieldCheck size={16} />{success}</div>}

      {sharedKey && (
        <div className="ecdh-result">
          <div className="ecdh-label">
            <strong>Derived Shared Secret</strong>
            <button onClick={() => copyText(sharedKey)}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <pre>{sharedKey}</pre>
          <p>
            Both parties should derive the same secret when they use their own
            private key and the other party's matching public key.
          </p>
        </div>
      )}
    </div>
  );
}

import './ECDHSection.css';
