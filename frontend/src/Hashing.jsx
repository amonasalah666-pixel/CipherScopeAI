import { useState } from "react";
import { Hash, Copy, RefreshCw, ShieldCheck } from "lucide-react";
import "./Hashing.css";

const API = "http://127.0.0.1:8000/api/modern/hash/sha256";

export default function Hashing() {
  const [message, setMessage] = useState("");
  const [hash, setHash] = useState("");
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");

  async function generateHash() {
    if (!message.trim()) {
      setStatus("Please enter text to hash.");
      return;
    }

    setLoading(true);
    setStatus("");

    try {
      const response = await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: message }),
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Hash generation failed.");

      setHash(data.hash);
      setStatus("SHA-256 hash generated successfully.");
    } catch (error) {
      setStatus(error.message);
    } finally {
      setLoading(false);
    }
  }

  async function copyHash() {
    await navigator.clipboard.writeText(hash);
    setStatus("Hash copied to clipboard.");
  }

  function reset() {
    setMessage("");
    setHash("");
    setStatus("");
  }

  return (
    <div className="hashing-workspace">
      <div className="hashing-intro">
        <ShieldCheck size={23} />
        <div>
          <strong>SHA-256 Hash Generator</strong>
          <p>Generate a cryptographic fingerprint for any text input.</p>
        </div>
      </div>

      <div className="hashing-info">
        <Hash size={19} />
        <div>
          <strong>How SHA-256 works</strong>
          <p>
            SHA-256 converts input data into a fixed 256-bit digest.
            It is a one-way hash function, not encryption.
          </p>
        </div>
      </div>

      <div className="hashing-field">
        <label>Input Text</label>
        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Enter the text you want to hash..."
        />
        <span>{message.length} characters</span>
      </div>

      <div className="hashing-actions">
        <button onClick={generateHash} disabled={loading || !message.trim()}>
          <Hash size={17} />
          {loading ? "Generating..." : "Generate SHA-256"}
        </button>
        <button className="hashing-reset" onClick={reset}>
          <RefreshCw size={16} /> Reset
        </button>
      </div>

      {hash && (
        <div className="hashing-result">
          <div className="hashing-result-heading">
            <strong>SHA-256 Digest</strong>
            <span>256 bits · 64 hexadecimal characters</span>
          </div>
          <code>{hash}</code>
          <button onClick={copyHash}>
            <Copy size={15} /> Copy Hash
          </button>
        </div>
      )}

      {status && <p className="hashing-status">{status}</p>}
    </div>
  );
}

