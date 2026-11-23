import { useState } from "react";
import { Fingerprint, ShieldCheck, LockKeyhole, CheckCircle, XCircle, Copy } from "lucide-react";
import "./PasswordSecurity.css";

const API = "http://127.0.0.1:8000/api/modern/password";

export default function PasswordSecurity() {
  const [algorithm, setAlgorithm] = useState("argon2");
  const [password, setPassword] = useState("");
  const [storedData, setStoredData] = useState(null);
  const [verifyPassword, setVerifyPassword] = useState("");
  const [verification, setVerification] = useState(null);
  const [status, setStatus] = useState("");
  const [loading, setLoading] = useState(false);

  async function hashPassword() {
    if (!password) {
      setStatus("Please enter a password.");
      return;
    }

    setLoading(true);
    setStatus("");
    setStoredData(null);
    setVerification(null);

    try {
      const response = await fetch(`${API}/hash`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password, algorithm }),
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Hashing failed.");

      setStoredData(data);
      setStatus("Password hash generated successfully.");
    } catch (error) {
      setStatus(error.message);
    } finally {
      setLoading(false);
    }
  }

  async function verifyPasswordAction() {
    if (!storedData || !verifyPassword) {
      setStatus("Generate a hash and enter a password to verify.");
      return;
    }

    setLoading(true);
    setStatus("");
    setVerification(null);

    try {
      const body = algorithm === "pbkdf2"
        ? { password: verifyPassword, stored_data: storedData.stored_data }
        : { password: verifyPassword, stored_hash: storedData.stored_hash };

      const response = await fetch(`${API}/verify`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...body, algorithm }),
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || "Verification failed.");

      setVerification(Boolean(data.valid));
      setStatus(data.valid ? "Password verified successfully." : "Password does not match.");
    } catch (error) {
      setStatus(error.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="password-workspace">
      <div className="password-intro">
        <ShieldCheck size={23} />
        <div>
          <strong>Password Protection Laboratory</strong>
          <p>Securely hash passwords and verify them without storing plaintext.</p>
        </div>
      </div>

      <div className="password-info">
        <LockKeyhole size={19} />
        <div>
          <strong>Password hashing is not encryption</strong>
          <p>Hashes are designed to be verified, not decrypted. Use a unique salt and a password-hashing algorithm.</p>
        </div>
      </div>

      <div className="password-field">
        <label>Hashing Algorithm</label>
        <select value={algorithm} onChange={(e) => {
          setAlgorithm(e.target.value);
          setStoredData(null);
          setVerification(null);
          setStatus("");
        }}>
          <option value="argon2">Argon2</option>
          <option value="pbkdf2">PBKDF2</option>
        </select>
      </div>

      <div className="password-field">
        <label>Password to Hash</label>
        <input
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          placeholder="Enter a password..."
        />
      </div>

      <button className="password-primary" onClick={hashPassword} disabled={loading || !password}>
        <Fingerprint size={17} /> {loading ? "Processing..." : "Generate Password Hash"}
      </button>

      {storedData && (
        <div className="password-result">
          <div className="password-result-heading">
            <strong>Generated Password Hash</strong>
            <span>{algorithm.toUpperCase()}</span>
          </div>
          <code>{storedData.stored_hash || JSON.stringify(storedData.stored_data)}</code>
          <button onClick={() => navigator.clipboard.writeText(storedData.stored_hash || JSON.stringify(storedData.stored_data))}>
            <Copy size={15} /> Copy Hash
          </button>
        </div>
      )}

      <div className="password-divider" />

      <h4>Verify Password</h4>
      <div className="password-field">
        <label>Enter Password to Verify</label>
        <input
          type="password"
          value={verifyPassword}
          onChange={(e) => setVerifyPassword(e.target.value)}
          placeholder="Enter password for verification..."
        />
      </div>

      <button className="password-primary" onClick={verifyPasswordAction} disabled={loading || !storedData || !verifyPassword}>
        <ShieldCheck size={17} /> Verify Password
      </button>

      {verification !== null && (
        <div className={`password-verification ${verification ? "success" : "failure"}`}>
          {verification ? <CheckCircle size={19} /> : <XCircle size={19} />}
          {verification ? "Password Matched" : "Password Does Not Match"}
        </div>
      )}

      {status && <p className="password-status">{status}</p>}
    </div>
  );
}

