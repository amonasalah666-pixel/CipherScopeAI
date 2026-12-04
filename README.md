# CipherScope AI

**An Interactive Computer Security & Cryptography Toolkit with AI-Powered Threat Detection**

CipherScope AI is an educational cybersecurity application that combines classical cryptography, modern cryptographic techniques, password security, hashing, digital signatures, and machine-learning-based threat detection.

The application uses a **React + Vite** frontend and a **FastAPI** backend, with Python modules implementing cryptographic operations and machine-learning models.

> **Academic Project:** CipherScope AI is designed for educational and demonstration purposes. It is not intended to replace professional cybersecurity tools or production security systems.

## Quick Start

### Requirements

- Python 3.12
- Node.js and npm

### Install dependencies

From the project root, open PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Set-Location frontend
npm ci
Set-Location ..
```

### Run the web application

Start the backend in one terminal from the project root:

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn api:app --reload
```

Start the frontend in a second terminal:

```powershell
Set-Location frontend
npm run dev
```

Open the Vite URL shown in the terminal (usually `http://localhost:5173`). The backend API is at `http://127.0.0.1:8000`, and its interactive documentation is at `http://127.0.0.1:8000/docs`.

---

## Table of Contents

- [Quick Start](#quick-start)
- [Project Overview](#project-overview)
- [Main Features](#main-features)
- [Technology Stack](#technology-stack)
- [Machine Learning Models](#machine-learning-models)
- [Model Evaluation](#model-evaluation)
- [Project Structure](#project-structure)
- [API Overview](#api-overview)
- [Datasets and Model Files](#datasets-and-model-files)
- [Limitations](#limitations)
- [Academic Deliverables](#academic-deliverables)
- [Testing & Quality Assurance](#testing--quality-assurance)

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

Model comparisons are started explicitly from the AI Performance Lab; opening the page does not trigger a full benchmark.

---

## Main Features

### 1. Classical Cryptography

Implementation of classical encryption and decryption algorithms:

- Caesar Cipher
- Additive Cipher
- Multiplicative Cipher
- Vigenere Cipher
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

The selected model is trained on demand from a deterministic, class-balanced sample of 12,000 emails drawn only from the training and validation partitions. The final test partition is excluded from interactive training and model selection. Benchmarking evaluates all candidates using a separate validation partition for model selection and an untouched test partition for reported test metrics.

The Linear SVM uses sigmoid probability calibration with three-fold cross-validation. Its score is an estimate based on this dataset, not a guarantee of real-world risk.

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

A comparison environment for examining model metrics and per-model confusion matrices. Benchmark results come from the evaluation split; they do not measure the separate live model trained on 12,000 messages.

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

The source dataset contains **82,486 records**. After removing duplicate emails and invalid rows, the current training workflow uses **82,077 unique, labeled records**:

| Class | Number of Records |
|---|---:|
| Phishing | 42,844 |
| Legitimate | 39,233 |
| **Total after cleaning** | **82,077** |

The implemented classification algorithms are:

- Logistic Regression
- Multinomial Naive Bayes
- Linear Support Vector Machine

### Malicious URL Detection

The URL detection system uses 15 extracted URL features to classify URLs.

Implemented models:

- Logistic Regression
- Random Forest

The Random Forest model is selected by validation F1. The URL benchmark uses nested `StratifiedGroupKFold` partitions (60% train, 20% validation, 20% test by URL rows) and keeps each registered domain entirely within one partition. Candidates are selected on validation F1; the selected model is refitted on train plus validation, then candidates are evaluated on the untouched test partition.

The URL model uses URL-shape features; it does not query live domain reputation, inspect page contents, or follow redirects. Brand/domain mismatch and punycode checks are additional heuristics, not proof of maliciousness. When the rule-based checks and model disagree, the scanner labels the result as conflicting signals and asks the user to verify the destination instead of presenting a low-risk verdict as conclusive.

The phishing benchmark uses a stratified 60/20/20 train/validation/test split. Its best model is selected by validation F1, and all reported metrics are calculated on the untouched test partition. The phishing dataset contains no source, campaign, or sender identifiers, so source-level grouping is unavailable. The live detector trains on a separate balanced 12,000-message sample drawn from train plus validation; benchmark test metrics do not measure that exact live model.

The phishing corpus is primarily English-language. Non-English messages have not been independently evaluated. Neither task has been validated here on a separate external dataset; the results remain dataset-specific rather than guarantees of real-world performance.

---

## Model Evaluation

The following metrics are based on the project's recorded evaluation results. They represent experimental results on the datasets and evaluation procedures used in this project, not guaranteed real-world detection performance.

### Phishing Email Detection

| Model | Validation F1 (selection) | Test Accuracy | Test Precision | Test Recall | Test F1 |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 98.88% | 98.82% | 98.55% | 99.21% | 98.88% |
| Naive Bayes | 97.45% | 97.11% | 99.21% | 95.22% | 97.17% |
| Linear SVM | 99.23% | 99.31% | 99.17% | 99.50% | 99.34% |

**Selected by validation F1:** Linear SVM. Test metrics are reported only after model selection.

### Malicious URL Detection

| Model | Validation F1 (selection) | Test Accuracy | Test Precision | Test Recall | Test F1 | Test ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 98.74% | 98.93% | 99.47% | 98.84% | 99.15% | 99.92% |
| Random Forest | 99.50% | 99.33% | 98.99% | 99.95% | 99.47% | 99.99% |

**Selected by validation F1:** Random Forest. URLs from each registered domain remain in only one split.

---

## Project Structure

```text

`uvicorn app:app --reload` is also supported as a compatibility entry point.text
CipherScopeAI/
|-- api.py
|-- app.py
|-- requirements.txt
|-- README.md
|-- classical_crypto/
|-- modern_crypto/
|-- ai_security/
|   |-- models/url_detector.joblib
|   |-- phishing_email.csv
|   `-- url_dataset.csv
|-- tests/
`-- frontend/
    |-- package.json
    |-- package-lock.json
    `-- src/
```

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

The pre-trained URL model artifact allows the application to use the saved model without retraining it every time. The shareable project archive includes both CSV datasets: the phishing dataset is required for email analysis, and the URL dataset is required only if the URL model needs to be retrained.

The phishing dataset contains email text; handle and share it according to your institution's data and privacy requirements.

Large datasets are excluded from Git through .gitignore to avoid unnecessarily increasing repository size. They are included in the prepared ZIP so classmates can run the AI features without obtaining separate files.

The URL model artifact was serialized with scikit-learn **1.9.1**. Install dependencies from `requirements.txt` in a fresh virtual environment before loading it; using a different scikit-learn version may produce compatibility warnings or invalid results.

---

## Limitations

- This project is an academic demonstration, not a production security platform.
- Machine-learning results depend on dataset quality and evaluation methodology.
- High evaluation scores do not guarantee detection of every real-world phishing email or malicious URL.
- Classical ciphers are educational examples and are not secure for modern communication.
- Cryptographic demonstrations should not be treated as substitutes for carefully reviewed production implementations.
- The ElGamal implementation uses a simplified 256-bit educational setup and is not suitable for real-world security.
- ECDH derives a shared key but does not authenticate the peer; applications need a separate authenticated key-exchange protocol.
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

**CipherScope AI — Explore Cryptography. Analyze Threats. Understand Security.**

## Academic Deliverables

- [Bilingual project report (Markdown)](docs/PROJECT_REPORT_BILINGUAL.md)
- [Bilingual presentation (PowerPoint)](docs/CipherScopeAI_Presentation_Bilingual.pptx)

Before submission, fill in the course, instructor, and team details in the report and slides. The assignment requires teams of 5–8 students unless the instructor approves an exception.

---

## Testing & Quality Assurance

### Backend System Audit
- 37 backend checks passed
- Frontend production build passed as a separate quality check

### Python Regression Tests
- 27 tests passed

### Frontend End-to-End Testing
- 29 tests passed
- Automated using Playwright with Chromium.

### Test Coverage
- Application loading and navigation
- Classical Cryptography: 8 ciphers, Brute Force and Frequency Analysis
- Modern Cryptography: AES, ChaCha20, DES, RSA, ElGamal and ECDH
- Invalid symmetric keys, wrong keys and tampered authenticated ciphertext
- Digital Signatures: RSA, ECDSA and Ed25519
- Password Security and Hashing
- AI Phishing Detection
- Malicious URL Detection
- Validation/test split integrity and domain-disjoint URL evaluation
- Per-model phishing confusion matrices (TP, TN, FP and FN)

### Test Summary

| Test Suite | Passed | Failed |
|---|---:|---:|
| Backend System Audit | 37 | 0 |
| Python Regression Tests | 27 | 0 |
| Frontend E2E Tests | 29 | 0 |
| **Total automated tests** | **93** | **0** |

All currently implemented automated tests passed successfully. ESLint and the frontend production build are tracked separately as quality checks.

### Run Tests
- Backend: `python tests/full_system_audit.py`
- Python regression tests: `python -m pytest tests -q`
- Frontend lint: from `frontend`, run `npm run lint`
- Frontend production build: from `frontend`, run `npm run build`
- Frontend E2E: from `frontend`, run `npx playwright test`
