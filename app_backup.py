import base64
import pandas as pd
import streamlit as st

from classical_crypto.caesar import caesar_encrypt, caesar_decrypt
from classical_crypto.vigenere import vigenere_encrypt, vigenere_decrypt
from classical_crypto.brute_force import caesar_brute_force
from classical_crypto.frequency_analysis import frequency_analysis
from classical_crypto.playfair import playfair_encrypt, playfair_decrypt
from classical_crypto.hill import hill_encrypt, hill_decrypt
from classical_crypto.affine import affine_encrypt, affine_decrypt
from classical_crypto.rail_fence import rail_fence_encrypt, rail_fence_decrypt

from ai_security.url_detector import analyze_url
from ai_security.phishing_detector import train_and_evaluate, predict_message

from modern_crypto.hashing import sha256_hash
from modern_crypto.aes_crypto import generate_aes_key, encrypt_message as aes_encrypt, decrypt_message as aes_decrypt
from modern_crypto.chacha_crypto import generate_chacha_key, encrypt_message as chacha_encrypt, decrypt_message as chacha_decrypt
from modern_crypto.ecdh_crypto import generate_ecdh_keys, derive_shared_key, serialize_public_key
from modern_crypto.rsa_crypto import generate_rsa_keys, encrypt_message as rsa_encrypt, decrypt_message as rsa_decrypt
from modern_crypto.digital_signature import (
    generate_signature_keys, sign_message, verify_signature,
    generate_ecdsa_keys, ecdsa_sign_message, ecdsa_verify_signature,
    generate_ed25519_keys, ed25519_sign_message, ed25519_verify_signature,
)
from modern_crypto.elgamal_crypto import generate_elgamal_keys, elgamal_encrypt, elgamal_decrypt
from modern_crypto.password_security import (
    hash_password_pbkdf2, verify_password_pbkdf2,
    hash_password_argon2, verify_password_argon2,
)

st.set_page_config(
    page_title="CipherScope AI",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- DESIGN SYSTEM --------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { --bg:#0b1220; --panel:#111d30; --panel2:#16263c; --line:#263b55;
        --cyan:#4de1d2; --teal:#12a89d; --muted:#9fb1c8; --white:#edf5ff; }
html, body, [class*="css"] { font-family: Inter, sans-serif; }
.stApp { background: radial-gradient(circle at 75% 0%, #172c43 0, #0b1220 48%, #080e19 100%); color:var(--white); }
.main .block-container { max-width:1450px; padding-top:2rem; padding-bottom:3rem; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#101c2e,#0c1727); border-right:1px solid var(--line); }
[data-testid="stSidebar"] .block-container { padding-top:1.8rem; }
h1,h2,h3 { color:var(--white)!important; letter-spacing:-.5px; }
p, label, .stMarkdown { color:#d4dfed; }
.hero { padding:30px 32px; border:1px solid #29475e; border-radius:22px;
        background:linear-gradient(115deg,rgba(18,168,157,.19),rgba(22,38,60,.94) 55%,rgba(24,48,73,.85));
        box-shadow:0 18px 55px rgba(0,0,0,.22); margin-bottom:22px; }
.hero-kicker { color:var(--cyan); font-size:12px; font-weight:800; letter-spacing:2px; }
.hero-title { color:#f4f9ff; font-size:38px; font-weight:800; margin:8px 0 4px; }
.hero-sub { color:#afc1d5; font-size:15px; }
.section-label { color:var(--cyan); font-size:12px; font-weight:800; letter-spacing:1.5px; }
.tool-card { background:linear-gradient(145deg,#172941,#111d30); border:1px solid #2b435d;
             border-radius:16px; padding:19px; min-height:132px; margin-bottom:10px; }
.tool-icon { font-size:25px; margin-bottom:8px; }
.tool-title { color:#f0f6ff; font-size:16px; font-weight:700; }
.tool-desc { color:#9fb1c8; font-size:12px; margin-top:6px; line-height:1.5; }
div[data-testid="stMetric"] { background:#14243a; border:1px solid #2b435d; padding:16px; border-radius:14px; }
div[data-testid="stMetricLabel"] { color:#9fb1c8; }
div[data-testid="stMetricValue"] { color:#53dfd0; }
.stButton > button { background:linear-gradient(100deg,#087f88,#10a99c); color:white; border:0;
                     border-radius:10px; font-weight:700; min-height:42px; }
.stButton > button:hover { background:linear-gradient(100deg,#0b9da5,#26c9b7); color:white; border:0; }
.stTextInput input, .stTextArea textarea, .stNumberInput input {
 background:#101e31!important; color:#f3f8ff!important; border:1px solid #34506b!important; border-radius:9px!important;
}
.stSelectbox div[data-baseweb="select"] > div { background:#101e31; border-color:#34506b; border-radius:9px; }
[data-testid="stAlert"] { border-radius:12px; }
[data-testid="stDataFrame"] { border:1px solid #2b435d; border-radius:10px; }
hr { border-color:#293e56; }
small, .muted { color:var(--muted); }
</style>
""", unsafe_allow_html=True)

PAGES = [
    "Home", "Classical Cryptography", "Modern Encryption", "Hashing",
    "Digital Signature", "AI Phishing Detector", "Password Security",
    "Malicious URL Detection", "Attack Demonstrations"
]
PAGE_META = {
    "Home": ("⌂", "Overview"),
    "Classical Cryptography": ("⌁", "Classic ciphers"),
    "Modern Encryption": ("⬡", "Secure encryption"),
    "Hashing": ("#️⃣", "One-way hashing"),
    "Digital Signature": ("✍️", "Authenticity"),
    "AI Phishing Detector": ("🧠", "Email intelligence"),
    "Password Security": ("🛡️", "Password protection"),
    "Malicious URL Detection": ("🔎", "URL risk analysis"),
    "Attack Demonstrations": ("⚔️", "Learn by testing"),
}

@st.cache_resource
def get_phishing_models():
    return train_and_evaluate()

def page_header(eyebrow, title, description):
    st.markdown(f'<div class="section-label">{eyebrow}</div><h1 style="margin:5px 0 4px">{title}</h1><p style="color:#9fb1c8;margin-top:0">{description}</p>', unsafe_allow_html=True)
    st.divider()

def card(icon, title, description):
    st.markdown(f'<div class="tool-card"><div class="tool-icon">{icon}</div><div class="tool-title">{title}</div><div class="tool-desc">{description}</div></div>', unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.markdown('<div style="font-size:30px">🔐</div><div style="font-size:20px;font-weight:800;color:#edf5ff">CipherScope <span style="color:#4de1d2">AI</span></div><div style="font-size:10px;letter-spacing:1.5px;color:#8fa8c2;margin:4px 0 20px">SECURITY TOOLKIT</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-label">WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio("Navigation", PAGES, label_visibility="collapsed",
                    format_func=lambda p: f"{PAGE_META[p][0]}   {p}")
    st.divider()
    st.caption("🔒 Educational security toolkit")
    st.caption("Built with Python · Streamlit · ML")

# -------------------- HOME --------------------
if page == "Home":
    st.markdown("""
    <div class="hero">
      <div class="hero-kicker">CYBERSECURITY • CRYPTOGRAPHY • MACHINE LEARNING</div>
      <div class="hero-title">CipherScope AI</div>
      <div class="hero-sub">A unified workspace for encryption, cryptographic analysis and AI-powered threat detection.</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<div class="section-label">YOUR SECURITY WORKSPACE</div>', unsafe_allow_html=True)
    st.write("")
    items = [
        ("🔐","Classical Cryptography","Six classical ciphers for message encryption and decryption."),
        ("⚡","Modern Encryption","AES, RSA, ChaCha20, ECDH and ElGamal."),
        ("#️⃣","Hashing","Generate SHA-256 message fingerprints."),
        ("✍️","Digital Signature","Create and verify RSA-PSS, ECDSA and Ed25519 signatures."),
        ("🧠","AI Phishing Detector","Compare machine-learning models and inspect suspicious emails."),
        ("🛡️","Password Security","Hash and verify passwords with PBKDF2 and Argon2id."),
        ("🔎","Malicious URL Detection","Inspect URL indicators and estimate risk."),
        ("⚔️","Attack Demonstrations","Explore brute force, frequency analysis and AES-GCM tampering."),
    ]
    for start in range(0, len(items), 4):
        cols = st.columns(4)
        for col, item in zip(cols, items[start:start+4]):
            with col:
                card(*item)
    st.write("")
    a,b,c = st.columns(3)
    a.metric("Classical Ciphers", "6")
    b.metric("Modern Algorithms", "5")
    c.metric("AI Models", "3")
    st.info("Choose a tool from the navigation panel to begin. This toolkit is intended for educational demonstrations.")

# -------------------- CLASSICAL CRYPTOGRAPHY --------------------
elif page == "Classical Cryptography":
    page_header("CLASSICAL CRYPTOGRAPHY", "Classical Cryptography", "Encrypt and decrypt messages using six traditional cipher algorithms.")
    algorithm = st.selectbox("Choose algorithm", ["Caesar Cipher","Vigenere Cipher","Playfair Cipher","Hill Cipher","Affine Cipher","Rail Fence Cipher"], key="classical_algorithm")
    operation = st.radio("Operation", ["Encrypt","Decrypt"], horizontal=True, key="classical_operation")
    message = st.text_area("Your message", height=140, key="classical_message")
    key = None
    with st.container(border=True):
        st.markdown("**Algorithm settings**")
        if algorithm == "Caesar Cipher":
            shift = st.number_input("Shift key",0,25,3)
        elif algorithm == "Vigenere Cipher":
            key = st.text_input("Keyword")
        elif algorithm == "Playfair Cipher":
            key = st.text_input("Playfair keyword")
        elif algorithm == "Hill Cipher":
            key_text = st.text_input("Four numbers separated by commas", "3,3,2,5")
        elif algorithm == "Affine Cipher":
            a,b = st.columns(2)
            with a: affine_a = st.number_input("Key a",1,25,5)
            with b: affine_b = st.number_input("Key b",0,25,8)
        else:
            rails = st.number_input("Number of rails",2,10,3)
    if st.button("Run cipher", type="primary", use_container_width=True):
        if not message:
            st.warning("Please enter a message.")
        else:
            try:
                if algorithm == "Caesar Cipher":
                    result = caesar_encrypt(message,int(shift)) if operation=="Encrypt" else caesar_decrypt(message,int(shift))
                elif algorithm == "Vigenere Cipher":
                    if not key or not key.isascii() or not key.isalpha(): raise ValueError("Enter an English alphabetic keyword.")
                    result = vigenere_encrypt(message,key) if operation=="Encrypt" else vigenere_decrypt(message,key)
                elif algorithm == "Playfair Cipher":
                    if not key or not key.strip(): raise ValueError("Please enter a keyword.")
                    result = playfair_encrypt(message,key) if operation=="Encrypt" else playfair_decrypt(message,key)
                elif algorithm == "Hill Cipher":
                    try: hill_key=[int(x.strip()) for x in key_text.split(",")]
                    except ValueError: raise ValueError("Enter four valid integers separated by commas.")
                    if len(hill_key)!=4: raise ValueError("Hill key must contain exactly four numbers.")
                    result = hill_encrypt(message,hill_key) if operation=="Encrypt" else hill_decrypt(message,hill_key)
                elif algorithm == "Affine Cipher":
                    result = affine_encrypt(message,int(affine_a),int(affine_b)) if operation=="Encrypt" else affine_decrypt(message,int(affine_a),int(affine_b))
                else:
                    result = rail_fence_encrypt(message,int(rails)) if operation=="Encrypt" else rail_fence_decrypt(message,int(rails))
                st.success("Operation completed successfully.")
                st.markdown("**OUTPUT**")
                st.code(result)
            except Exception as error:
                st.error(f"Operation failed: {error}")

# -------------------- MODERN ENCRYPTION --------------------
elif page == "Modern Encryption":
    page_header("MODERN CRYPTOGRAPHY", "Modern Encryption", "Explore authenticated encryption, public-key cryptography and key exchange.")
    algorithm = st.selectbox("Algorithm",["AES","RSA","ChaCha20-Poly1305","ECDH","ElGamal"],key="modern_algorithm")
    if algorithm == "RSA":
        st.info("RSA uses a public key for encryption and a private key for decryption.")
        if st.button("Generate RSA key pair"):
            private_key,public_key=generate_rsa_keys()
            st.session_state["rsa_public_key"]=public_key; st.session_state["rsa_private_key"]=private_key
            st.success("RSA keys generated.")
        if "rsa_public_key" in st.session_state:
            operation=st.radio("Operation",["Encrypt","Decrypt"],horizontal=True,key="rsa_operation")
            if operation=="Encrypt":
                message=st.text_area("Message",key="rsa_message")
                if st.button("Encrypt with RSA"):
                    if not message: st.warning("Enter a message.")
                    else:
                        try:
                            ciphertext=rsa_encrypt(message,st.session_state["rsa_public_key"])
                            st.success("Encryption complete."); st.code(base64.b64encode(ciphertext).decode("ascii"))
                        except Exception as error: st.error(f"Encryption failed: {error}")
            else:
                cipher=st.text_area("Base64 ciphertext",key="rsa_ciphertext_input")
                if st.button("Decrypt with RSA"):
                    try:
                        plaintext=rsa_decrypt(base64.b64decode(cipher,validate=True),st.session_state["rsa_private_key"])
                        st.success("Decryption complete."); st.text_area("Plaintext",plaintext,disabled=True)
                    except Exception: st.error("Decryption failed. Check the ciphertext and current key pair.")
    elif algorithm in ("AES","ChaCha20-Poly1305"):
        is_aes=algorithm=="AES"
        st.info("AES-256-GCM" if is_aes else "Authenticated encryption using ChaCha20-Poly1305.")
        enc,dec=st.tabs(["Encrypt","Decrypt"])
        with enc:
            message=st.text_area("Message to encrypt",key="aes_message" if is_aes else "chacha_message")
            if st.button("Generate key and encrypt",key="aes_encrypt_btn" if is_aes else "chacha_encrypt_btn"):
                if not message: st.warning("Enter a message.")
                else:
                    key_bytes=generate_aes_key() if is_aes else generate_chacha_key()
                    data=aes_encrypt(message,key_bytes) if is_aes else chacha_encrypt(message,key_bytes)
                    st.success("Encryption completed.")
                    st.caption("Save the key securely; it is required for decryption.")
                    st.write("Key"); st.code(base64.b64encode(key_bytes).decode("ascii"))
                    st.write("Nonce"); st.code(data["nonce"])
                    st.write("Ciphertext"); st.code(data["ciphertext"])
        with dec:
            key_text=st.text_input("Base64 key",key="aes_key_input" if is_aes else "chacha_key_input")
            nonce=st.text_input("Nonce",key="aes_nonce_input" if is_aes else "chacha_nonce_input")
            cipher=st.text_area("Ciphertext",key="aes_ciphertext_input" if is_aes else "chacha_ciphertext_input")
            if st.button("Decrypt message",key="aes_decrypt_btn" if is_aes else "chacha_decrypt_btn"):
                try:
                    key_bytes=base64.b64decode(key_text,validate=True)
                    fn=aes_decrypt if is_aes else chacha_decrypt
                    plaintext=fn({"nonce":nonce,"ciphertext":cipher},key_bytes)
                    st.success("Decryption completed."); st.text_area("Decrypted message",plaintext,disabled=True)
                except Exception: st.error("Decryption failed. Check the key, nonce and ciphertext.")
    elif algorithm == "ECDH":
        st.subheader("X25519 key exchange")
        st.write("Alice and Bob independently derive the same shared key using their private key and the other party's public key.")
        if st.button("Generate Alice and Bob keys"):
            try:
                apr,apu=generate_ecdh_keys(); bpr,bpu=generate_ecdh_keys()
                ash=derive_shared_key(apr,bpu); bsh=derive_shared_key(bpr,apu)
                st.session_state["ecdh_demo"]={"alice":serialize_public_key(apu),"bob":serialize_public_key(bpu),"ash":ash.hex(),"bsh":bsh.hex(),"match":ash==bsh}
                st.success("Key exchange completed.")
            except Exception as error: st.error(f"ECDH failed: {error}")
        if "ecdh_demo" in st.session_state:
            data=st.session_state["ecdh_demo"]
            left,right=st.columns(2)
            with left: st.markdown("**Alice public key**"); st.code(data["alice"])
            with right: st.markdown("**Bob public key**"); st.code(data["bob"])
            st.markdown("**Shared-key comparison**")
            x,y=st.columns(2)
            with x: st.caption("Alice"); st.code(data["ash"])
            with y: st.caption("Bob"); st.code(data["bsh"])
            st.success("Both parties derived the same key." if data["match"] else "Shared keys do not match.")
            st.warning("Educational demo: shared secrets are displayed for verification. Never expose them in production.")
    else:
        st.subheader("ElGamal encryption")
        st.info("Asymmetric encryption demonstration.")
        if st.button("Generate ElGamal keys"):
            st.session_state["elgamal_keys"]=generate_elgamal_keys()
            st.session_state.pop("elgamal_ciphertext",None)
            st.success("ElGamal keys generated.")
        if "elgamal_keys" in st.session_state:
            keys=st.session_state["elgamal_keys"]
            st.write("Public key"); st.code(str(keys["public_key"]))
            message=st.text_area("Message to encrypt",key="elgamal_message")
            if st.button("Encrypt message"):
                if not message: st.warning("Enter a message.")
                else:
                    try:
                        st.session_state["elgamal_ciphertext"]=elgamal_encrypt(message,keys["public_key"],keys["p"],keys["g"])
                        st.success("Encrypted."); st.code(str(st.session_state["elgamal_ciphertext"]))
                    except Exception as error: st.error(f"Encryption failed: {error}")
            if "elgamal_ciphertext" in st.session_state and st.button("Decrypt message"):
                try:
                    c1,c2=st.session_state["elgamal_ciphertext"]
                    plain=elgamal_decrypt(c1,c2,keys["private_key"],keys["p"])
                    st.success("Decrypted message"); st.code(plain)
                except Exception as error: st.error(f"Decryption failed: {error}")
        else: st.warning("Generate ElGamal keys first.")

# -------------------- HASHING --------------------
elif page == "Hashing":
    page_header("MESSAGE INTEGRITY", "SHA-256 Hashing", "Generate a fixed-length digital fingerprint for any text.")
    message=st.text_area("Enter message",height=150,key="hash_message")
    if st.button("Generate SHA-256 hash",type="primary"):
        if not message: st.warning("Please enter a message.")
        else:
            st.success("Hash generated.")
            st.code(sha256_hash(message))
            st.caption("SHA-256 produces a 256-bit one-way hash. It is not encryption and cannot be reversed.")

# -------------------- DIGITAL SIGNATURE --------------------
elif page == "Digital Signature":
    page_header("AUTHENTICITY & INTEGRITY", "Digital Signature", "Sign messages and verify their authenticity with three algorithms.")
    algorithm=st.selectbox("Signature algorithm",["RSA-PSS","ECDSA","Ed25519"],key="signature_algorithm")
    funcs={
        "RSA-PSS":(generate_signature_keys,sign_message,verify_signature),
        "ECDSA":(generate_ecdsa_keys,ecdsa_sign_message,ecdsa_verify_signature),
        "Ed25519":(generate_ed25519_keys,ed25519_sign_message,ed25519_verify_signature),
    }
    generate_keys,sign,verify=funcs[algorithm]
    st.info(f"Selected algorithm: {algorithm}")
    if st.button("Generate signature key pair"):
        private_key,public_key=generate_keys()
        st.session_state["signature_private_key"]=private_key
        st.session_state["signature_public_key"]=public_key
        st.session_state["signature_algorithm_used"]=algorithm
        st.success("Signature keys generated.")
    ready=st.session_state.get("signature_algorithm_used")==algorithm and "signature_private_key" in st.session_state
    if ready:
        operation=st.radio("Operation",["Sign message","Verify signature"],horizontal=True,key="signature_operation")
        if operation=="Sign message":
            message=st.text_area("Message to sign",key="sign_message")
            if st.button("Create digital signature"):
                if not message.strip(): st.warning("Enter a message.")
                else:
                    try:
                        signature=sign(message,st.session_state["signature_private_key"])
                        encoded=base64.b64encode(signature).decode("ascii")
                        st.session_state["digital_signature"]=encoded
                        st.success("Signature created."); st.code(encoded)
                        st.caption("Save the signature to verify the message later.")
                    except Exception as error: st.error(f"Signing failed: {error}")
        else:
            message=st.text_area("Original message",key="verify_message")
            signature_text=st.text_area("Base64 signature",key="verify_signature")
            if st.button("Verify digital signature"):
                if not message.strip() or not signature_text.strip(): st.warning("Enter both message and signature.")
                else:
                    try:
                        signature=base64.b64decode(signature_text,validate=True)
                        valid=verify(message,signature,st.session_state["signature_public_key"])
                        if valid: st.success("Valid signature — message is authentic.")
                        else: st.error("Invalid signature — message may have been modified.")
                    except Exception as error: st.error(f"Verification error: {error}")
    else: st.warning("Generate keys for the selected algorithm first.")

# -------------------- PASSWORD SECURITY --------------------
elif page == "Password Security":
    page_header("CREDENTIAL PROTECTION", "Password Security", "Hash and verify passwords using PBKDF2-HMAC-SHA256 or Argon2id.")
    algorithm=st.selectbox("Hashing algorithm",["PBKDF2-HMAC-SHA256","Argon2id"],key="password_algorithm")
    password=st.text_input("Password",type="password",key="password_input")
    if st.button("Hash password",type="primary"):
        if not password: st.warning("Enter a password.")
        else:
            result=hash_password_pbkdf2(password) if algorithm=="PBKDF2-HMAC-SHA256" else hash_password_argon2(password)
            st.session_state["password_hash_result"]=result
            st.session_state["password_algorithm_used"]=algorithm
            st.success("Password hash generated.")
    if "password_hash_result" in st.session_state:
        result=st.session_state["password_hash_result"]
        if st.session_state["password_algorithm_used"]=="PBKDF2-HMAC-SHA256":
            a,b=st.columns(2)
            with a: st.caption("Salt"); st.code(result["salt"])
            with b: st.caption("Hash"); st.code(result["hash"])
        else: st.code(result)
        st.divider(); st.subheader("Verify password")
        verify_password=st.text_input("Password to verify",type="password",key="verify_password_input")
        if st.button("Verify password"):
            if not verify_password: st.warning("Enter a password.")
            elif st.session_state["password_algorithm_used"]!=algorithm: st.warning("Choose the same algorithm used to create the hash.")
            else:
                valid=verify_password_pbkdf2(verify_password,result) if algorithm=="PBKDF2-HMAC-SHA256" else verify_password_argon2(verify_password,result)
                st.success("Password verified successfully.") if valid else st.error("Incorrect password.")

# -------------------- AI PHISHING DETECTOR --------------------
elif page == "AI Phishing Detector":
    page_header("MACHINE LEARNING", "AI Phishing Detector", "Evaluate three machine-learning models and analyze a message for phishing indicators.")
    st.info("The detector uses the project's email dataset and compares Logistic Regression, Naive Bayes and Linear SVM.")
    try:
        with st.spinner("Loading dataset and training models. This may take a moment..."):
            models,results=get_phishing_models()
        st.success("Models are ready.")
        metric_cols=st.columns(4)
        best_model_name=results.loc[results["F1 Score"].idxmax(),"Model"]
        best_row=results[results["Model"]==best_model_name].iloc[0]
        for col,(label,value) in zip(metric_cols,[("Best model",best_model_name),("Accuracy",f'{best_row["Accuracy"]:.2%}'),("Precision",f'{best_row["Precision"]:.2%}'),("F1 score",f'{best_row["F1 Score"]:.2%}')]):
            with col: st.metric(label,value)
        st.subheader("Model comparison")
        st.dataframe(results.style.format({"Accuracy":"{:.2%}","Precision":"{:.2%}","Recall":"{:.2%}","F1 Score":"{:.2%}"}),use_container_width=True,hide_index=True)
        st.subheader("Confusion matrix")
        matrix_model=st.selectbox("Inspect model",results["Model"].tolist(),key="confusion_matrix_model")
        row=results[results["Model"]==matrix_model].iloc[0]
        cm=pd.DataFrame([[int(row["True Negative"]),int(row["False Positive"])],[int(row["False Negative"]),int(row["True Positive"])]],
                         index=["Actual legitimate","Actual phishing"],columns=["Predicted legitimate","Predicted phishing"])
        st.dataframe(cm,use_container_width=True)
        st.caption("TN: correctly identified legitimate · FP: legitimate flagged · FN: phishing missed · TP: correctly detected phishing.")
        st.divider(); st.subheader("Analyze an email")
        selected_model=st.selectbox("AI algorithm",list(models.keys()),index=list(models.keys()).index(best_model_name))
        message=st.text_area("Paste email or message",height=170,placeholder="Paste the message you want to inspect...")
        if st.button("Analyze message",type="primary"):
            if not message.strip(): st.warning("Enter a message first.")
            else:
                analysis=predict_message(models[selected_model],message)
                if analysis["predicted_label"]=="phishing": st.error("⚠️ Potential phishing / spam detected.")
                else: st.success("✓ Likely legitimate message.")
                st.metric("Phishing score",f'{analysis["phishing_score"]*100:.1f}%')
                st.caption(f"Selected algorithm: {selected_model}. This is an experimental model estimate, not a guarantee that a message is safe.")
    except Exception as error:
        st.error(f"AI model error: {error}")

# -------------------- MALICIOUS URL DETECTION --------------------
elif page == "Malicious URL Detection":
    page_header("WEB THREAT ANALYSIS", "Malicious URL Detection", "Inspect URL characteristics and identify potentially suspicious links.")
    st.warning("Educational rule-based analysis only. A low-risk result does not guarantee that a URL is safe.")
    url=st.text_input("URL to analyze",placeholder="https://example.com",key="url_input")
    if st.button("Analyze URL",type="primary"):
        if not url.strip(): st.warning("Enter a URL.")
        else:
            try:
                result=analyze_url(url)
                score=result["risk_score"]
                a,b=st.columns([1,2])
                with a: st.metric("Risk score",f"{score}/100")
                with b:
                    if result["label"]=="High Risk": st.error("High risk URL detected")
                    elif result["label"]=="Suspicious": st.warning("Suspicious URL")
                    else: st.success("Low risk URL")
                st.subheader("Risk factors")
                if result["reasons"]:
                    for reason in result["reasons"]: st.write(f"• {reason}")
                else: st.write("No suspicious indicators were detected.")
                with st.expander("View extracted URL features"): st.json(result["features"])
            except Exception as error: st.error(f"URL analysis failed: {error}")

# -------------------- ATTACK DEMONSTRATIONS --------------------
elif page == "Attack Demonstrations":
    page_header("SECURITY LAB", "Attack Demonstrations", "Explore selected cryptographic attacks and defensive mechanisms.")
    tab1,tab2,tab3=st.tabs(["Caesar brute force","Frequency analysis","AES-GCM tampering"])
    with tab1:
        st.subheader("Caesar cipher brute force")
        st.write("Try all 25 possible Caesar cipher keys.")
        ciphertext=st.text_input("Encrypted message",placeholder="Khoor Zruog",key="brute_force_input")
        if st.button("Run brute force",key="brute_force_button"):
            if not ciphertext.strip(): st.warning("Enter an encrypted message.")
            else:
                results=caesar_brute_force(ciphertext)
                st.success("All 25 possible keys were tested.")
                st.dataframe([{"Key":r["key"],"Decrypted candidate":r["text"]} for r in results],use_container_width=True,hide_index=True)
    with tab2:
        st.subheader("Letter frequency analysis")
        text=st.text_area("Text to analyze",key="frequency_input")
        if st.button("Analyze frequency"):
            if not text.strip(): st.warning("Enter some text.")
            else:
                frequencies=frequency_analysis(text)
                rows=[{"Letter":letter,"Count":data["count"],"Frequency (%)":data["percentage"]} for letter,data in frequencies.items() if data["count"]>0]
                if rows: st.dataframe(rows,use_container_width=True,hide_index=True)
                else: st.info("No English letters were found.")
    with tab3:
        st.subheader("AES-GCM tampering attack")
        st.write("Modify encrypted data and observe how authenticated encryption rejects tampering.")
        demo_message=st.text_input("Original message",value="My secret message",key="aes_tampering_input")
        if st.button("Run tampering demo"):
            try:
                demo_key=generate_aes_key()
                encrypted=aes_encrypt(demo_message,demo_key)
                st.success("Message encrypted.")
                st.caption("Original ciphertext"); st.code(encrypted["ciphertext"])
                plain=aes_decrypt(encrypted,demo_key)
                st.success(f"Original message decrypted: {plain}")
                tampered=encrypted.copy()
                raw=bytearray(base64.b64decode(tampered["ciphertext"]))
                if not raw: raise ValueError("Ciphertext is empty.")
                raw[0]^=1
                tampered["ciphertext"]=base64.b64encode(bytes(raw)).decode("ascii")
                st.warning("Ciphertext was modified.")
                try:
                    aes_decrypt(tampered,demo_key)
                    st.error("Tampering was not detected.")
                except Exception:
                    st.success("Tampering detected — AES-GCM rejected the modified ciphertext.")
            except Exception as error: st.error(f"Demo failed: {error}")

st.markdown("<div style='text-align:center;color:#71869f;font-size:11px;padding:28px 0 5px'>CIPHERSCOPE AI · CRYPTOGRAPHY & AI SECURITY TOOLKIT · EDUCATIONAL USE</div>",unsafe_allow_html=True)
