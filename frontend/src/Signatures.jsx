import { useState } from "react";
import { ShieldCheck, KeyRound, FileSignature, CheckCircle, XCircle, Copy } from "lucide-react";
import "./Signatures.css";

const API = "http://127.0.0.1:8000/api/modern/signatures";

export default function Signatures() {
  const [algorithm, setAlgorithm] = useState("ed25519");
  const [publicKey, setPublicKey] = useState("");
  const [privateKey, setPrivateKey] = useState("");
  const [message, setMessage] = useState("");
  const [signature, setSignature] = useState("");
  const [verifyMessage, setVerifyMessage] = useState("");
  const [verifySignature, setVerifySignature] = useState("");
  const [status, setStatus] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  async function request(path, body) {
    setLoading(true);
    setStatus("");
    setResult(null);
    try {
      const response = await fetch(`${API}/${algorithm}/${path}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Request failed");
      return data;
    } catch (error) {
      setStatus(error.message);
      return null;
    } finally {
      setLoading(false);
    }
  }

  async function generateKeys() {
    const data = await request("generate-keys", {});
    if (data) {
      setPublicKey(data.public_key);
      setPrivateKey(data.private_key);
      setStatus("Key pair generated successfully.");
    }
  }

  async function signMessage() {
    const data = await request("sign", {
      message,
      private_key: privateKey,
    });
    if (data) {
      setSignature(data.signature);
      setStatus("Message signed successfully.");
    }
  }

  async function verifySignatureAction() {
    const data = await request("verify", {
      message: verifyMessage,
      signature: verifySignature,
      public_key: publicKey,
    });
    if (data) {
      setResult(data);
      setStatus(data.valid ? "Signature is valid." : "Signature is invalid.");
    }
  }

  const copy = (value) => navigator.clipboard.writeText(value);

  return (
    <div className="signature-workspace">
      <div className="signature-intro">
        <ShieldCheck size={22} />
        <div>
          <strong>Digital Signature Laboratory</strong>
          <p>Generate keys, sign messages, and verify authenticity.</p>
        </div>
      </div>

      <div className="signature-field">
        <label>Signature Algorithm</label>
        <select value={algorithm} onChange={(e) => {
          setAlgorithm(e.target.value);
          setPublicKey("");
          setPrivateKey("");
          setSignature("");
          setResult(null);
        }}>
          <option value="ed25519">Ed25519</option>
          <option value="rsa">RSA-PSS</option>
          <option value="ecdsa">ECDSA</option>
        </select>
      </div>

      <button className="signature-primary" onClick={generateKeys} disabled={loading}>
        <KeyRound size={17} /> Generate Key Pair
      </button>

      <div className="signature-key-grid">
        <div className="signature-field">
          <label>Public Key</label>
          <textarea value={publicKey} readOnly placeholder="Generated public key..." />
          {publicKey && <button onClick={() => copy(publicKey)}><Copy size={14} /> Copy</button>}
        </div>
        <div className="signature-field">
          <label>Private Key</label>
          <textarea value={privateKey} readOnly placeholder="Generated private key..." />
          {privateKey && <button onClick={() => copy(privateKey)}><Copy size={14} /> Copy</button>}
        </div>
      </div>

      <div className="signature-divider" />

      <div className="signature-field">
        <label>Message to Sign</label>
        <textarea value={message} onChange={(e) => setMessage(e.target.value)} placeholder="Enter the original message..." />
      </div>
      <button className="signature-primary" onClick={signMessage} disabled={loading || !privateKey || !message.trim()}>
        <FileSignature size={17} /> Sign Message
      </button>

      {signature && (
        <div className="signature-field">
          <label>Digital Signature</label>
          <textarea value={signature} readOnly />
          <button onClick={() => copy(signature)}><Copy size={14} /> Copy Signature</button>
        </div>
      )}

      <div className="signature-divider" />

      <h4>Verify Signature</h4>
      <div className="signature-field">
        <label>Message to Verify</label>
        <textarea value={verifyMessage} onChange={(e) => setVerifyMessage(e.target.value)} placeholder="Enter the signed message..." />
      </div>
      <div className="signature-field">
        <label>Signature</label>
        <textarea value={verifySignature} onChange={(e) => setVerifySignature(e.target.value)} placeholder="Paste the signature..." />
      </div>
      <button className="signature-primary" onClick={verifySignatureAction} disabled={loading || !publicKey || !verifyMessage.trim() || !verifySignature.trim()}>
        <ShieldCheck size={17} /> Verify Signature
      </button>

      {result && (
        <div className={`signature-result ${result.valid ? "valid" : "invalid"}`}>
          {result.valid ? <CheckCircle size={20} /> : <XCircle size={20} />}
          {result.valid ? "Signature verified successfully" : "Signature verification failed"}
        </div>
      )}
      {status && <p className="signature-status">{status}</p>}
    </div>
  );
}

import './Signatures.css';
