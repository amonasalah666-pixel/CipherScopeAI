
# 🔐 CipherScope AI
### Cryptography & AI Security Toolkit

CipherScope AI is an educational cybersecurity application that combines classical cryptography, modern encryption techniques, password security, digital signatures, and AI-powered phishing detection in one interactive platform.

## 🎯 Project Objectives

- Demonstrate classical and modern cryptographic algorithms.
- Explore secure password hashing and verification.
- Understand digital signatures and data integrity.
- Detect potentially malicious emails using Machine Learning.
- Analyze suspicious URLs using rule-based security checks.
- Demonstrate common cryptographic attacks for educational purposes.

## 🚀 Features

### 1. Classical Cryptography
- Caesar Cipher
- Vigenère Cipher
- Playfair Cipher
- Hill Cipher
- Affine Cipher
- Rail Fence Cipher

### 2. Modern Encryption
- AES-256-GCM
- RSA-OAEP
- ChaCha20-Poly1305
- ECDH (X25519 + HKDF)
- ElGamal (Educational Demonstration)

### 3. Hashing
- SHA-256

### 4. Digital Signatures
- RSA-PSS
- ECDSA
- Ed25519

### 5. Password Security
- PBKDF2-HMAC-SHA256
- Argon2id
- Password Hashing and Verification

### 6. AI Phishing Detector
Uses Machine Learning techniques:
- TF-IDF for text feature extraction
- Logistic Regression
- Multinomial Naive Bayes
- Linear Support Vector Machine (SVM)
- Model comparison and evaluation
- Confusion Matrix

### 7. Malicious URL Detection
A rule-based system that extracts URL features and assigns a risk score based on suspicious indicators.

### 8. Attack Demonstrations
- Caesar Cipher Brute Force
- Letter Frequency Analysis
- AES-GCM Tampering Detection

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Cryptography
- Argon2-CFFI

## 📁 Project Structure

```text
CipherScopeAI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── classical_crypto/
│   ├── caesar.py
│   ├── vigenere.py
│   ├── playfair.py
│   ├── hill.py
│   ├── affine.py
│   ├── rail_fence.py
│   ├── brute_force.py
│   └── frequency_analysis.py
│
├── modern_crypto/
│   ├── aes_crypto.py
│   ├── rsa_crypto.py
│   ├── chacha_crypto.py
│   ├── ecdh_crypto.py
│   ├── elgamal_crypto.py
│   ├── hashing.py
│   ├── digital_signature.py
│   └── password_security.py
│
├── ai_security/
│   ├── phishing_detector.py
│   ├── url_detector.py
│   └── Phishing_Email.csv
│
└── tests/
```

## ⚙️ Installation and Setup

### 1. Clone or Download the Project

Download the project files to your computer.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser, usually at:

http://localhost:8501

## 📊 Machine Learning Dataset

The AI Phishing Detector uses an email dataset containing legitimate and phishing/spam examples.

The application extracts text features using TF-IDF and trains multiple classification models to compare their performance.

Model evaluation includes:
- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

## ⚠️ Educational Disclaimer

CipherScope AI is developed for educational and academic demonstration purposes.

- The URL detector uses rule-based analysis and does not guarantee website safety.
- Machine Learning predictions are not a substitute for professional security analysis.
- The ElGamal implementation is a simplified educational demonstration and is not intended for production use.
- Do not use real passwords, private keys, or confidential information during demonstrations.

## 👩‍💻 Project Information

**Project Name:** CipherScope AI

**Field:** Computer Security & Cryptography

**Application Type:** Interactive Cybersecurity Toolkit

**Interface:** Streamlit

---

*Protect. Verify. Detect.*

## 📈 Machine Learning Evaluation Results

The phishing detection system was evaluated using a real-world email dataset containing 82,486 records.

### Dataset Distribution

- Total Emails: 82,486
- Phishing Emails: 42,891
- Legitimate Emails: 39,595

### Training and Testing Split

- Training Set: 70%
- Testing Set: 30%
- Random State: 42
- Stratified Sampling: Enabled

### Model Comparison

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 98.71% | 98.56% | 98.97% | 98.77% |
| Naive Bayes | 97.18% | 99.22% | 95.34% | 97.24% |
| Linear SVM | 99.20% | 99.18% | 99.29% | 99.23% |

### Best Performing Model

Linear SVM achieved the highest accuracy of 99.20% and an F1 Score of 99.23% among the three evaluated models.

### Evaluation Note

These results represent performance on a held-out test split from the available dataset. Further evaluation on independent datasets is recommended to assess generalization.
