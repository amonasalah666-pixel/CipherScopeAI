# CipherScope AI

**An Interactive Computer Security & Cryptography Toolkit with AI-Powered Threat Detection**

CipherScope AI is an educational cybersecurity application that combines classical cryptography, modern cryptographic techniques, password security, hashing, digital signatures, and machine-learning-based threat detection.

The application uses a **React + Vite** frontend and a **FastAPI** backend, with Python modules implementing cryptographic operations and machine-learning models.

> **Academic Project:** CipherScope AI is designed for educational and demonstration purposes. It is not intended to replace professional cybersecurity tools or production security systems.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Main Features](#main-features)
- [Technology Stack](#technology-stack)
- [Machine Learning Models](#machine-learning-models)
- [Model Evaluation](#model-evaluation)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [API Overview](#api-overview)
- [Datasets and Model Files](#datasets-and-model-files)
- [Limitations](#limitations)

---

## Project Overview

CipherScope AI provides an interactive environment for exploring cryptographic algorithms and cybersecurity concepts.

The project combines traditional encryption techniques with modern cryptographic methods and machine-learning-based detection systems.

The application is organized into several sections:

- Dashboard Overview
- Classical Cryptography
- Cryptanalysis Lab
- Modern Cryptography
- AI Phishing Detector
- Malicious URL Detection
- Password Security
- Hashing & Digital Signatures
- AI Performance Lab
- Settings

---

## Main Features

### 1. Classical Cryptography

Implementation of classical encryption and decryption algorithms:

- Caesar Cipher
- Additive Cipher
- Multiplicative Cipher
- VigenÃ¨re Cipher
- Playfair Cipher
- Affine Cipher
- Hill Cipher
- Rail Fence Cipher

Additional cryptanalysis functionality:

- Brute-force analysis
- Frequency analysis
- Cryptanalysis tools

### 2. Modern Cryptography

Interactive demonstrations of modern cryptographic algorithms and techniques:

- AES
- ChaCha20
- DES
- RSA
- ElGamal
- Elliptic Curve Diffie-Hellman (ECDH)

### 3. AI Phishing Email Detection

An AI-powered email classification system that analyzes email text and predicts whether a message is:

- Phishing
- Legitimate

The system uses TF-IDF text feature extraction and machine-learning classification algorithms.

Available models:

- Logistic Regression
- Naive Bayes
- Linear Support Vector Machine (SVM)

### 4. Malicious URL Detection

A machine-learning-based system that analyzes URL characteristics to identify potentially malicious URLs.

The system uses extracted URL features and trained classification models to estimate whether a URL is legitimate or phishing-related.

Available models:

- Logistic Regression
- Random Forest

### 5. Password Security

Password security demonstrations, including:

- Password hashing
- Password verification
- Argon2
- PBKDF2

### 6. Hashing and Digital Signatures

Cryptographic demonstrations including:

- SHA-256 hashing
- RSA digital signatures
- ECDSA signatures
- Ed25519 signatures

### 7. Cryptanalysis Lab

An interactive environment for experimenting with classical cipher analysis and cryptanalysis techniques.

### 8. AI Performance Lab

A comparison environment for examining the performance of available machine-learning models using evaluation metrics.

---

## Technology Stack

### Frontend

- React
- Vite
- JavaScript
- CSS
- Lucide React
- Recharts

### Backend

- Python
- FastAPI
- Uvicorn

### Machine Learning

- Scikit-learn
- Pandas
- NumPy
- TF-IDF Vectorization
- Logistic Regression
- Multinomial Naive Bayes
- Linear SVM
- Random Forest

### Cryptography and Security

- PyCryptodome
- Cryptography
- Argon2-CFFI
- TLDExtract

---

## Machine Learning Models

### Phishing Email Detection

The phishing email detection system uses TF-IDF to transform email text into numerical features before classification.

The dataset contains **82,486 email records**:

| Class | Number of Records |
|---|---:|
| Phishing | 42,891 |
| Legitimate | 39,595 |
| **Total** | **82,486** |

The implemented classification algorithms are:

- Logistic Regression
- Multinomial Naive Bayes
- Linear Support Vector Machine

### Malicious URL Detection

The URL detection system uses 15 extracted URL features to classify URLs.

Implemented models:

- Logistic Regression
- Random Forest

The Random Forest model is selected as the best-performing model based on the recorded evaluation results.

---

## Model Evaluation

The following metrics are based on the project's recorded evaluation results. They represent experimental results on the datasets and evaluation procedures used in this project, not guaranteed real-world detection performance.

### Phishing Email Detection

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 98.80% | 98.51% | 99.21% | 98.86% |
| Naive Bayes | 97.21% | 99.22% | 95.41% | 97.28% |
| Linear SVM | 99.23% | 99.04% | 99.49% | 99.26% |

**Best recorded model:** Linear SVM

### Malicious URL Detection

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 99.28% | 99.89% | 98.96% | 99.42% | 99.80% |
| Random Forest | 99.40% | 99.12% | 99.94% | 99.53% | 99.99% |

**Best recorded model:** Random Forest

---

## Project Structure

```text
CipherScopeAI/
â”‚
â”œâ”€â”€ api.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ README.md
â”œâ”€â”€ .gitignore
â”‚
â”œâ”€â”€ classical_crypto/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ caesar.py
â”‚   â”œâ”€â”€ multiplicative.py
â”‚   â”œâ”€â”€ vigenere.py
â”‚   â”œâ”€â”€ playfair.py
â”‚   â”œâ”€â”€ affine.py
â”‚   â”œâ”€â”€ hill.py
â”‚   â”œâ”€â”€ rail_fence.py
â”‚   â”œâ”€â”€ brute_force.py
â”‚   â”œâ”€â”€ frequency_analysis.py
â”‚   â””â”€â”€ cryptanalysis.py
â”‚
â”œâ”€â”€ ai_security/
â”‚   â”œâ”€â”€ models/
â”‚   â”‚   â””â”€â”€ url_detector.joblib
â”‚   â”œâ”€â”€ phishing_email.csv
â”‚   â””â”€â”€ url_dataset.csv
â”‚
â””â”€â”€ frontend/
    â”œâ”€â”€ package.json
    â”œâ”€â”€ index.html
    â””â”€â”€ src/
        â”œâ”€â”€ main.jsx
        â”œâ”€â”€ App.jsx
        â”œâ”€â”€ App.css
        â”œâ”€â”€ index.css
        â”œâ”€â”€ DashboardOverview.jsx
        â”œâ”€â”€ DashboardOverview.css
        â”œâ”€â”€ CryptanalysisLab.jsx
        â”œâ”€â”€ CryptanalysisLab.css
        â”œâ”€â”€ AIPerformanceLab.jsx
        â”œâ”€â”€ AIPerformanceLab.css
        â”œâ”€â”€ ModernCrypto.jsx
        â”œâ”€â”€ ModernCrypto.css
        â”œâ”€â”€ RSASection.jsx
        â”œâ”€â”€ RSASection.css
        â”œâ”€â”€ ElGamalSection.jsx
        â”œâ”€â”€ ElGamalSection.css
        â”œâ”€â”€ ECDHSection.jsx
        â”œâ”€â”€ ECDHSection.css
        â”œâ”€â”€ PhishingDetector.jsx
        â”œâ”€â”€ PhishingDetector.css
        â”œâ”€â”€ URLDetector.jsx
        â”œâ”€â”€ URLDetector.css
        â”œâ”€â”€ PasswordSecurity.jsx
        â”œâ”€â”€ PasswordSecurity.css
        â”œâ”€â”€ Hashing.jsx
        â”œâ”€â”€ Hashing.css
        â”œâ”€â”€ Signatures.jsx
        â””â”€â”€ Signatures.css

---

## Installation

### 1. Create a Python Virtual Environment

Run the following command:

python -m venv .venv

### 2. Activate the Environment

On Windows PowerShell, run:

.\.venv\Scripts\Activate.ps1

### 3. Install Backend Dependencies

pip install -r requirements.txt

### 4. Install Frontend Dependencies

Open a terminal and navigate to the frontend directory:

cd frontend

Then install the dependencies:

npm install

---

## Running the Application

Run the backend and frontend in separate terminals.

### Backend

From the project root directory, run:

uvicorn api:app --reload

The backend will be available at:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### Frontend

Open another terminal and run:

cd frontend
npm run dev

Open the local address displayed by Vite, usually:

http://localhost:5173

---

## API Overview

### Classical Cryptography

- POST /api/classical/caesar
- POST /api/classical/additive
- POST /api/classical/multiplicative
- POST /api/classical/vigenere
- POST /api/classical/playfair
- POST /api/classical/affine
- POST /api/classical/hill
- POST /api/classical/rail-fence
- POST /api/classical/brute-force
- POST /api/classical/frequency-analysis

### Modern Cryptography

- POST /api/modern/rsa/
- POST /api/modern/elgamal/
- POST /api/modern/ecdh/
- POST /api/modern/{algorithm}/
- POST /api/modern/signatures/{algorithm}/
- POST /api/modern/hash/sha256
- POST /api/modern/password/

### AI Security

- GET /api/security/phishing/health
- GET /api/security/phishing/models
- POST /api/security/phishing/analyze
- GET /api/security/url/models
- POST /api/security/url/analyze

---

## Datasets and Model Files

The project uses datasets for machine-learning training and evaluation.

Important files include:

- ai_security/phishing_email.csv
- ai_security/url_dataset.csv
- ai_security/models/url_detector.joblib

The pre-trained URL model artifact allows the application to use the saved model without retraining it every time.

The datasets are needed when reproducing the corresponding training and evaluation workflows.

Large datasets are excluded from Git through .gitignore to avoid unnecessarily increasing repository size. Anyone reproducing the experiments must provide the required dataset files locally.

---

## Limitations

- This project is an academic demonstration, not a production security platform.
- Machine-learning results depend on dataset quality and evaluation methodology.
- High evaluation scores do not guarantee detection of every real-world phishing email or malicious URL.
- Classical ciphers are educational examples and are not secure for modern communication.
- Cryptographic demonstrations should not be treated as substitutes for carefully reviewed production implementations.
- The application should not be used as the sole protection against cybersecurity threats.

---

## Project Purpose

CipherScope AI aims to provide a practical and interactive learning experience by combining:

- Classical cryptography
- Modern cryptographic algorithms
- Password security
- Hashing and digital signatures
- AI-based phishing detection
- Malicious URL classification
- Machine-learning model evaluation

**CipherScope AI â€” Explore Cryptography. Analyze Threats. Understand Security.**

## Testing & Quality Assurance

### Backend System Audit
- 37 tests passed
- 0 failures

### Frontend End-to-End Testing
- 26 tests passed
- 0 failures
- Automated using Playwright with Chromium.

### Test Coverage
- Application loading and navigation
- Classical Cryptography: 8 ciphers, Brute Force and Frequency Analysis
- Modern Cryptography: AES, ChaCha20, DES, RSA, ElGamal and ECDH
- Digital Signatures: RSA, ECDSA and Ed25519
- Password Security and Hashing
- AI Phishing Detection
- Malicious URL Detection

### Test Summary

| Test Suite | Passed | Failed |
|---|---:|---:|
| Backend System Audit | 37 | 0 |
| Frontend E2E Tests | 26 | 0 |
| **Total** | **63** | **0** |

All currently implemented automated tests passed successfully.

### Run Tests
- Backend: `python tests/full_system_audit.py`
- Frontend: `npx playwright test`
