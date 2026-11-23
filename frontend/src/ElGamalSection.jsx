import { useState } from "react";
import {
  KeyRound,
  LockKeyhole,
  UnlockKeyhole,
  Copy,
  RefreshCw,
  ShieldCheck,
  AlertTriangle,
} from "lucide-react";

const API = "http://127.0.0.1:8000/api/modern/elgamal";

export default function ElGamalSection() {
  const [publicKey, setPublicKey] = useState("");
  const [prime, setPrime] = useState("");
  const [generator, setGenerator] = useState("");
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

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "ElGamal operation failed.");
    }

    return data;
  }

  async function generateKeys() {
    setLoading(true);
    setError("");
    setResult("");

    try {
      const data = await request("generate-keys");
      setPublicKey(String(data.public_key));
      setPrime(String(data.p));
      setGenerator(String(data.g));
      setPrivateKey(String(data.private_key));
      setCiphertext("");
      setResult("ElGamal key pair generated successfully.");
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

        if (!prime || !generator) {
          throw new Error("Generate a key pair first to obtain p and g.");
        }

        const data = await request("encrypt", {
          text: message,
          public_key: publicKey,
          p: prime,
          g: generator,
        });

        const encrypted = JSON.stringify({
          c1: data.c1,
          c2: data.c2
        }, null, 2);
        setCiphertext(encrypted);
        setResult(encrypted);
      } else {
        if (!privateKey.trim() || !ciphertext.trim()) {
          throw new Error("Enter ciphertext and provide the private key.");
        }

        let parsedCiphertext;
        try {
          parsedCiphertext = JSON.parse(ciphertext);
        } catch {
          throw new Error("Ciphertext must be valid JSON.");
        }

        if (!prime) {
          throw new Error("Generate a key pair first to obtain p.");
        }

        if (
          parsedCiphertext.c1 === undefined ||
          parsedCiphertext.c2 === undefined
        ) {
          throw new Error("Ciphertext must contain c1 and c2.");
        }

        const data = await request("decrypt", {
          c1: String(parsedCiphertext.c1),
          c2: String(parsedCiphertext.c2),
          private_key: privateKey,
          p: prime,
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
    <div className="elgamal-workspace">
      <div className="elgamal-description">
        <div className="elgamal-icon"><KeyRound size={22} /></div>
        <div>
          <h3>ElGamal Encryption</h3>
          <p>Public-key encryption based on the discrete logarithm problem</p>
        </div>
      </div>

      <button
        className="elgamal-primary"
        onClick={generateKeys}
        disabled={loading}
      >
        <RefreshCw size={15} />
        {loading ? "Processing..." : "Generate ElGamal Keys"}
      </button>

      <div className="elgamal-key-grid">
        <div className="elgamal-field">
          <div className="elgamal-label">
            <label>Public Key (JSON)</label>
            <button onClick={() => copyText(publicKey)} disabled={!publicKey}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <textarea
            value={publicKey}
            onChange={(e) => setPublicKey(e.target.value)}
            placeholder="Generated public key..."
            rows={5}
          />
        </div>

        <div className="elgamal-field">
          <div className="elgamal-label">
            <label>Private Key</label>
            <button onClick={() => copyText(privateKey)} disabled={!privateKey}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <textarea
            value={privateKey}
            onChange={(e) => setPrivateKey(e.target.value)}
            placeholder="Generated private key..."
            rows={5}
          />
        </div>
      </div>

      <div className="elgamal-panel">
        <div className="elgamal-tabs">
          <button
            className={operation === "encrypt" ? "active" : ""}
            onClick={() => {
              setOperation("encrypt");
              setError("");
              setResult("");
            }}
          >
            <LockKeyhole size={15} /> Encrypt
          </button>
          <button
            className={operation === "decrypt" ? "active" : ""}
            onClick={() => {
              setOperation("decrypt");
              setError("");
              setResult("");
            }}
          >
            <UnlockKeyhole size={15} /> Decrypt
          </button>
        </div>

        {operation === "encrypt" ? (
          <div className="elgamal-field">
            <label>Plaintext Message</label>
            <textarea
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Enter a message..."
              rows={4}
            />
          </div>
        ) : (
          <div className="elgamal-field">
            <label>Ciphertext (JSON)</label>
            <textarea
              value={ciphertext}
              onChange={(e) => setCiphertext(e.target.value)}
              placeholder="Paste encrypted JSON..."
              rows={4}
            />
          </div>
        )}

        <button
          className="elgamal-primary elgamal-process"
          onClick={processMessage}
          disabled={loading}
        >
          {operation === "encrypt"
            ? <LockKeyhole size={15} />
            : <UnlockKeyhole size={15} />}
          {loading ? "Processing..." : operation === "encrypt" ? "Encrypt Message" : "Decrypt Message"}
        </button>
      </div>

      {error && <div className="elgamal-error">{error}</div>}

      {result && (
        <div className="elgamal-result">
          <div className="elgamal-label">
            <strong>Operation Result</strong>
            <button onClick={() => copyText(result)}>
              <Copy size={13} /> Copy
            </button>
          </div>
          <pre>{result}</pre>
        </div>
      )}

      <div className="elgamal-warning">
        <AlertTriangle size={17} />
        <span>
          Educational demonstration only: this implementation uses a simplified
          ElGamal setup and should not be used to protect real-world sensitive data.
        </span>
      </div>
    </div>
  );
}

import './ElGamalSection.css';
