import base64
import math
from datetime import datetime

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
from modern_crypto.aes_crypto import (
    generate_aes_key,
    encrypt_message as aes_encrypt,
    decrypt_message as aes_decrypt,
)
from modern_crypto.chacha_crypto import (
    generate_chacha_key,
    encrypt_message as chacha_encrypt,
    decrypt_message as chacha_decrypt,
)
from modern_crypto.des_crypto import (
    generate_des_key,
    encrypt_message as des_encrypt,
    decrypt_message as des_decrypt,
)
from modern_crypto.ecdh_crypto import (
    generate_ecdh_keys,
    derive_shared_key,
    serialize_public_key,
)
from modern_crypto.rsa_crypto import (
    generate_rsa_keys,
    encrypt_message as rsa_encrypt,
    decrypt_message as rsa_decrypt,
)
from modern_crypto.digital_signature import (
    generate_signature_keys,
    sign_message,
    verify_signature,
    generate_ecdsa_keys,
    ecdsa_sign_message,
    ecdsa_verify_signature,
    generate_ed25519_keys,
    ed25519_sign_message,
    ed25519_verify_signature,
)
from modern_crypto.elgamal_crypto import (
    generate_elgamal_keys,
    elgamal_encrypt,
    elgamal_decrypt,
)
from modern_crypto.password_security import (
    hash_password_pbkdf2,
    verify_password_pbkdf2,
    hash_password_argon2,
    verify_password_argon2,
)


# -------------------- PAGE CONFIGURATION --------------------

st.set_page_config(
    page_title="CipherScope AI",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
:root {
  --bg:#070b14; --panel:#101827; --panel2:#172338; --line:#26364d;
  --cyan:#55e6d2; --purple:#9c8cff; --muted:#91a2ba; --white:#f4f7fc;
}
html {scroll-behavior:smooth;}
html, body, [class*="css"] {font-family:Inter,ui-sans-serif,system-ui,sans-serif;}
.stApp {background:radial-gradient(ellipse at 82% -8%,rgba(43,92,139,.25),transparent 42%),linear-gradient(145deg,#080e19 0%,#090f1b 55%,#080c15 100%);color:var(--white);}
.main .block-container {max-width:1440px;padding:2.2rem 2.5rem 3.5rem;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#101a2a 0%,#0b1220 100%);border-right:1px solid #26364d;}
[data-testid="stSidebar"] .block-container {padding:1.5rem 1.05rem;}
[data-testid="stSidebar"] [data-testid="stRadio"] > label {font-size:10px!important;font-weight:800!important;letter-spacing:1.6px;text-transform:uppercase;color:#7f94ae!important;margin:16px 0 8px;}
[data-testid="stSidebar"] [role="radiogroup"] {gap:5px;}
[data-testid="stSidebar"] [role="radiogroup"] label {padding:9px 11px;border-radius:11px;border:1px solid transparent;transition:all .18s ease;}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {background:#18283d;border-color:#2a405b;}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:linear-gradient(100deg,rgba(30,178,170,.16),rgba(123,105,220,.12));border:1px solid rgba(85,230,210,.35);}
[data-testid="stSidebar"] [role="radiogroup"] label p {font-size:13px;font-weight:600;color:#dce7f5;}
h1,h2,h3,h4 {color:var(--white)!important;letter-spacing:-.55px;}
p,label,.stMarkdown {color:#d2deed;}
.section-label {color:var(--cyan);font-size:10px;font-weight:800;letter-spacing:2px;text-transform:uppercase;margin-bottom:9px;}
.hero {position:relative;overflow:hidden;padding:42px 44px;border:1px solid #304763;border-radius:25px;background:radial-gradient(circle at 86% 18%,rgba(156,140,255,.22),transparent 30%),linear-gradient(112deg,rgba(20,153,150,.22),rgba(17,31,51,.98) 48%,rgba(30,33,67,.82));box-shadow:0 24px 70px rgba(0,0,0,.24);margin-bottom:28px;}
.hero:after {content:'⌘';position:absolute;right:7%;top:0%;font-size:190px;line-height:1;color:rgba(100,226,215,.08);font-weight:900;transform:rotate(-12deg);}
.hero-kicker {color:var(--cyan);font-size:10px;font-weight:800;letter-spacing:2.5px;}
.hero-title {color:#f6f8ff;font-size:clamp(32px,4vw,48px);font-weight:900;letter-spacing:-1.8px;margin:12px 0 9px;line-height:1.08;}
.hero-sub {color:#b5c5d9;font-size:14px;max-width:720px;line-height:1.8;}
.hero-pill {display:inline-block;padding:6px 10px;border:1px solid rgba(85,230,210,.28);border-radius:99px;background:rgba(85,230,210,.08);color:#a9f2e8;font-size:10px;font-weight:800;letter-spacing:1px;margin-top:17px;}
.dashboard-strip {display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:0 0 18px;padding:12px 16px;border:1px solid rgba(85,230,210,.2);border-radius:14px;background:linear-gradient(100deg,rgba(18,168,157,.10),rgba(24,38,61,.55));}
.dashboard-strip strong {color:#eaf7ff;font-size:12px;letter-spacing:.3px;}
.dashboard-strip span {color:#91a9c2;font-size:11px;}
.dashboard-dot {display:inline-block;width:8px;height:8px;border-radius:50%;background:#55e6d2;box-shadow:0 0 12px rgba(85,230,210,.8);margin-right:8px;}
.activity-preview {border:1px solid #2a405a;border-radius:15px;background:linear-gradient(145deg,rgba(22,38,59,.85),rgba(13,23,39,.92));padding:17px 18px;min-height:150px;}
.activity-preview-title {font-size:12px;font-weight:800;color:#eaf2fc;margin-bottom:10px;}
.activity-preview-item {display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid rgba(62,83,109,.35);font-size:11px;color:#b8c8dc;}
.activity-preview-item:last-child {border-bottom:0;}
.command-topline {display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:10px 14px;margin-bottom:18px;border:1px solid #29445d;border-radius:12px;background:linear-gradient(90deg,rgba(14,160,151,.12),rgba(20,34,55,.82));}
.command-brand {font-size:10px;font-weight:900;letter-spacing:2px;color:#dcecff;}
.command-live {font-size:10px;font-weight:800;letter-spacing:1px;color:#73ead9;}
.command-live i {display:inline-block;width:7px;height:7px;margin-right:7px;border-radius:50%;background:#55e6d2;box-shadow:0 0 11px #55e6d2;}
.command-hero {padding:25px 26px;border:1px solid #2a4960;border-radius:18px;background:radial-gradient(ellipse at 5% 5%,rgba(22,180,165,.17),transparent 43%),radial-gradient(ellipse at 95% 95%,rgba(91,101,210,.17),transparent 42%),linear-gradient(135deg,#12263a,#101a2c 70%);min-height:220px;}
.command-eyebrow {font-size:9px;font-weight:900;letter-spacing:2.2px;color:#55e6d2;}
.command-headline {font-size:clamp(29px,3.4vw,42px);font-weight:900;line-height:1.08;letter-spacing:-1.5px;color:#f3f7ff;margin:13px 0 10px;}
.command-copy {font-size:12px;line-height:1.8;color:#a9bbd1;max-width:680px;}
.command-chip {display:inline-block;margin:15px 6px 0 0;padding:6px 9px;border:1px solid #31546a;border-radius:7px;background:rgba(22,183,166,.09);color:#9af0e4;font-size:9px;font-weight:900;letter-spacing:.7px;}
.command-panel {height:100%;padding:18px;border:1px solid #2b435e;border-radius:16px;background:linear-gradient(150deg,#172b42,#101b2c);}
.command-panel-label {font-size:9px;font-weight:900;letter-spacing:1.6px;color:#8da9c8;}
.command-panel-title {font-size:17px;font-weight:900;color:#f0f6ff;margin:8px 0 14px;}
.command-row {display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid rgba(83,111,143,.28);}
.command-row b {display:block;font-size:11px;color:#e8f1ff;}
.command-row small {display:block;font-size:9px;color:#91a8c3;margin-top:3px;}
.command-symbol {width:28px;height:28px;display:flex;align-items:center;justify-content:center;border-radius:8px;background:rgba(85,230,210,.09);color:#7be9db;font-size:14px;}
.section-kicker {font-size:9px;font-weight:900;letter-spacing:2px;color:#55e6d2;margin:5px 0 6px;}
.module-card {min-height:145px;padding:16px;border:1px solid #2b435e;border-radius:14px;background:linear-gradient(145deg,#172b42,#101b2c);transition:transform .18s,border-color .18s,box-shadow .18s;}
.module-card:hover {transform:translateY(-3px);border-color:#55e6d2;box-shadow:0 12px 28px rgba(0,0,0,.22);}
.module-card .module-icon {font-size:21px;margin-bottom:11px;}
.module-card .module-name {font-size:12px;font-weight:900;color:#eff6ff;line-height:1.4;}
.module-card .module-desc {font-size:10px;line-height:1.6;color:#9eb1c9;margin-top:6px;}
.activity-empty {padding:13px;border:1px dashed #38506b;border-radius:10px;color:#91a8c3;font-size:11px;line-height:1.7;}

.tool-card {min-height:154px;background:linear-gradient(145deg,rgba(24,42,65,.95),rgba(14,24,40,.98));border:1px solid #2a405a;border-radius:17px;padding:19px 18px;margin-bottom:13px;box-shadow:0 10px 26px rgba(0,0,0,.13);transition:all .2s ease;}
.tool-card:hover {border-color:#55e6d2;transform:translateY(-3px);box-shadow:0 15px 34px rgba(0,0,0,.22);}
.tool-icon {font-size:24px;margin-bottom:12px;}
.tool-title {color:#f1f6ff;font-size:14px;font-weight:800;line-height:1.4;}
.tool-desc {color:#9fb1c8;font-size:11px;margin-top:7px;line-height:1.65;}
a.card-link {text-decoration:none!important;display:block;}
[data-testid="stMetric"] {background:linear-gradient(145deg,#17263b,#101a2b);border:1px solid #2a405a;padding:15px 17px;border-radius:15px;}
[data-testid="stMetricLabel"] {color:#a9bad0!important;font-size:12px;}
[data-testid="stMetricValue"] {color:var(--cyan)!important;font-weight:800;}
.stButton>button {background:linear-gradient(100deg,#087f88,#119f9b);color:#fff;border:1px solid #20b8ae;border-radius:11px;font-weight:700;min-height:43px;transition:all .18s ease;}
.stButton>button:hover {background:linear-gradient(100deg,#0b9da5,#28c9b7);color:#fff;border-color:#6de9dc;transform:translateY(-1px);}
.stButton>button:focus {box-shadow:0 0 0 .2rem rgba(77,225,210,.2);}
.stTextInput input,.stTextArea textarea,.stNumberInput input {background:#0c1727!important;color:#f3f8ff!important;border:1px solid #344c68!important;border-radius:10px!important;}
.stTextInput input:focus,.stTextArea textarea:focus,.stNumberInput input:focus {border-color:#4bd9ce!important;box-shadow:0 0 0 1px #4bd9ce!important;}
.stSelectbox div[data-baseweb="select"]>div,.stMultiSelect div[data-baseweb="select"]>div {background:#0c1727;border-color:#344c68;border-radius:10px;}
[data-testid="stTabs"] button {color:#aebfd3;font-weight:700;}
[data-testid="stTabs"] button[aria-selected="true"] {color:var(--cyan);border-bottom-color:var(--cyan);}
[data-testid="stExpander"] {background:rgba(17,29,48,.75);border:1px solid #2b435d;border-radius:12px;}
[data-testid="stAlert"] {border-radius:12px;border:1px solid rgba(120,160,190,.2);}
[data-testid="stDataFrame"] {border:1px solid #2b435d;border-radius:12px;overflow:hidden;}
[data-testid="stVerticalBlockBorderWrapper"] {border-color:#2b435d!important;border-radius:15px!important;background:rgba(16,29,48,.45);}
hr {border-color:#293f59!important;}
small,.muted {color:var(--muted);}
footer {visibility:hidden;}
@media(max-width:800px){.main .block-container{padding:1rem .8rem 2rem}.hero{padding:26px 22px}.hero:after{font-size:100px;right:3%;top:18%}.tool-card{min-height:130px}}
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


# -------------------- SECTIONS --------------------

# (anchor id, icon, title, short description)
SECTIONS = [
    ("classical", "🔐", "Classical Cryptography", "Six traditional ciphers: Caesar, Vigenère, Playfair, Hill, Affine and Rail Fence."),
    ("modern", "⚡", "Modern Encryption", "Explore AES-GCM, RSA, ChaCha20-Poly1305, X25519 key exchange and ElGamal."),
    ("hashing", "#️⃣", "Hashing", "Create SHA-256 fingerprints and understand one-way message integrity."),
    ("signature", "✍️", "Digital Signature", "Sign and verify messages using RSA-PSS, ECDSA and Ed25519."),
    ("phishing", "🧠", "AI Phishing Detector", "Compare ML models and inspect explainable phishing indicators."),
    ("password", "🛡️", "Password Security", "Hash and verify passwords with PBKDF2-HMAC-SHA256 and Argon2id."),
    ("url", "🔎", "Malicious URL Detection", "Analyze URL features and identify suspicious link characteristics."),
    ("attacks", "⚔️", "Attack Demonstrations", "Learn through Caesar brute force, frequency analysis and AES-GCM tampering."),
]

# Approximate English letter frequencies (%), used in the frequency demo.
ENGLISH_FREQ = {
    "A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25, "E": 12.70, "F": 2.23,
    "G": 2.02, "H": 6.09, "I": 6.97, "J": 0.15, "K": 0.77, "L": 4.03,
    "M": 2.41, "N": 6.75, "O": 7.51, "P": 1.93, "Q": 0.10, "R": 5.99,
    "S": 6.33, "T": 9.06, "U": 2.76, "V": 0.98, "W": 2.36, "X": 0.15,
    "Y": 1.97, "Z": 0.07,
}


# -------------------- HELPER FUNCTIONS --------------------

@st.cache_resource
def get_phishing_models():
    return train_and_evaluate()


def page_header(anchor, eyebrow, title, description):
    st.markdown(
        f'<div id="{anchor}" style="scroll-margin-top:70px;height:40px"></div>'
        f'<div class="section-label">{eyebrow}</div>'
        f'<h1 style="margin:5px 0 4px">{title}</h1>'
        f'<p style="color:#9fb1c8;margin-top:0">{description}</p>',
        unsafe_allow_html=True,
    )
    st.divider()


def card(anchor, icon, title, description):
    st.markdown(
        f'<div class="tool-card">'
        f'<div class="tool-icon">{icon}</div>'
        f'<div class="tool-title">{title}</div>'
        f'<div class="tool-desc">{description}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def log_activity(tool_name, operation, status="Success"):
    """
    Store session-only activity metadata.
    Status: "Success", "Rejected" (a correct negative result such as an
    invalid signature) or "Failed" (an actual error).
    Never store messages, passwords, keys or ciphertext.
    """
    log = st.session_state.setdefault("activity_log", [])
    log.insert(0, {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Tool": tool_name,
        "Operation": operation,
        "Status": status,
    })
    st.session_state["activity_log"] = log[:50]


def get_activity_log():
    return st.session_state.get("activity_log", [])

def open_workspace(page):
    st.session_state["workspace_page"] = page


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


# ============================================================
# HERO + TOOLKIT (top of the page)
# ============================================================

def render_hero():
    """Render an evidence-based security command dashboard."""
    activity = get_activity_log()
    total = len(activity)
    tools_used = len({item.get("Tool", "") for item in activity if item.get("Tool")})
    successful = sum(item.get("Status") == "Success" for item in activity)
    rejected = sum(item.get("Status") == "Rejected" for item in activity)
    failed = sum(item.get("Status") == "Failed" for item in activity)
    success_rate = (successful / total * 100) if total else 0

    st.markdown(
        '<div class="command-topline">'
        '<div class="command-brand">CIPHERSCOPE <span style="color:#55e6d2">/</span> SECURITY COMMAND CENTER</div>'
        '<div class="command-live"><i></i> SESSION WORKSPACE READY</div>'
        '</div>',
        unsafe_allow_html=True,
    )

    hero_col, panel_col = st.columns([1.55, 1], gap="medium")
    with hero_col:
        st.markdown("""
        <div class="command-hero">
          <div class="command-eyebrow">CYBERSECURITY &nbsp;·&nbsp; CRYPTOGRAPHY &nbsp;·&nbsp; MACHINE LEARNING</div>
          <div class="command-headline">See the signal.<br><span style="color:#55e6d2;">Understand the threat.</span></div>
          <div class="command-copy">A hands-on security lab for encryption, digital trust, password protection and AI-assisted threat investigation — all in one workspace.</div>
          <span class="command-chip">8 INTEGRATED MODULES</span>
          <span class="command-chip">CLASSICAL + MODERN CRYPTO</span>
          <span class="command-chip">AI-ASSISTED ANALYSIS</span>
        </div>
        """, unsafe_allow_html=True)

    with panel_col:
        st.markdown("""
        <div class="command-panel">
          <div class="command-panel-label">CAPABILITY SNAPSHOT</div>
          <div class="command-panel-title">Security operations toolkit</div>
          <div class="command-row"><div class="command-symbol">⌘</div><div><b>Cryptographic protection</b><small>AES · RSA · Hashing · Digital signatures</small></div></div>
          <div class="command-row"><div class="command-symbol">◈</div><div><b>Threat investigation</b><small>Phishing classification · URL indicators</small></div></div>
          <div class="command-row"><div class="command-symbol">◎</div><div><b>Security learning lab</b><small>Password security · Attack demonstrations</small></div></div>
          <div style="margin-top:11px;padding:9px 10px;border-radius:9px;background:rgba(85,230,210,.08);color:#8ceee1;font-size:9px;font-weight:900;letter-spacing:.7px;">EDUCATIONAL ANALYSIS WORKSPACE</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">SESSION TELEMETRY · LIVE SESSION COUNTS</div>', unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4, gap="small")
    m1.metric("Operations", total)
    m2.metric("Modules used", tools_used)
    m3.metric("Successful", successful)
    m4.metric("Success rate", f"{success_rate:.0f}%")

    st.markdown("<div style='height:17px'></div>", unsafe_allow_html=True)
    chart_col, threat_col = st.columns([1.15, 1], gap="medium")

    with chart_col:
        st.markdown('<div class="command-panel">', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-label">OPERATION ANALYTICS</div>', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-title">Activity by security module</div>', unsafe_allow_html=True)
        if activity:
            activity_frame = pd.DataFrame(activity)
            chart_data = (
                activity_frame.groupby(["Tool", "Status"])
                .size().unstack(fill_value=0)
            )
            for status in ["Success", "Rejected", "Failed"]:
                if status not in chart_data.columns:
                    chart_data[status] = 0
            chart_data = chart_data[["Success", "Rejected", "Failed"]]
            st.bar_chart(chart_data, use_container_width=True, height=230)
            st.caption("Counts are calculated from operations recorded in this browser session.")
        else:
            st.markdown(
                '<div class="activity-empty">No session operations yet. '
                'Use any encryption, hashing, signature or detection tool and this chart will populate from real activity.</div>',
                unsafe_allow_html=True,
            )
        st.markdown('</div>', unsafe_allow_html=True)

    with threat_col:
        st.markdown('<div class="command-panel">', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-label">AI SECURITY OVERVIEW</div>', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-title">Phishing intelligence</div>', unsafe_allow_html=True)
        model_results = st.session_state.get("phishing_model_results")
        latest_analysis = st.session_state.get("phishing_analysis")

        if model_results is not None and not model_results.empty:
            best_idx = model_results["F1 Score"].idxmax()
            best = model_results.loc[best_idx]
            a, b = st.columns(2)
            a.metric("Best model", str(best["Model"]))
            b.metric("Best F1 score", f'{float(best["F1 Score"]):.2%}')
            st.caption("Metrics are shown after the phishing models have been trained on the project's evaluation split.")
        else:
            st.markdown(
                '<div class="activity-empty">AI model metrics have not been loaded in this session yet. '
                'Open <b>AI Phishing Detector</b> and train the models to display the measured results here.</div>',
                unsafe_allow_html=True,
            )

        if latest_analysis:
            analysis = latest_analysis["analysis"]
            label = analysis.get("predicted_label", "unknown")
            score = float(analysis.get("phishing_score", 0))
            st.divider()
            if label == "phishing":
                st.error(f"Latest message: potential phishing · score {score:.1%}")
            else:
                st.success(f"Latest message: likely legitimate · phishing score {score:.1%}")
            st.caption(f"Model: {latest_analysis.get('model', 'Unknown')} · Latest analysis in this session")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:17px'></div>", unsafe_allow_html=True)
    st.markdown('<div class="section-kicker">MISSION CONTROL</div>', unsafe_allow_html=True)
    st.markdown("### Select a security workspace")
    st.caption("Choose a module from the cards below or use the navigation panel to open its tools.")

    for row_start in range(0, len(SECTIONS), 4):
        cols = st.columns(4, gap="small")
        for col, item in zip(cols, SECTIONS[row_start:row_start + 4]):
            anchor, icon, title, description = item
            with col:
                st.markdown(
                    f'<div class="module-card">'
                    f'<div class="module-icon">{icon}</div>'
                    f'<div class="module-name">{title}</div>'
                    f'<div class="module-desc">{description}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                st.button(
                    "OPEN WORKSPACE  →",
                    key=f"mission_open_{anchor}",
                    use_container_width=True,
                    on_click=open_workspace,
                    args=(title,),
                )

    st.markdown("<div style='height:17px'></div>", unsafe_allow_html=True)
    recent_col, health_col = st.columns([1.35, 1], gap="medium")

    with recent_col:
        st.markdown('<div class="command-panel">', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-label">AUDIT TRAIL</div>', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-title">Recent session activity</div>', unsafe_allow_html=True)
        if activity:
            recent = pd.DataFrame(activity[:8])
            display_cols = [col for col in ["Time", "Tool", "Operation", "Status"] if col in recent.columns]
            st.dataframe(recent[display_cols], use_container_width=True, hide_index=True)
        else:
            st.markdown(
                '<div class="activity-empty">No operations recorded yet. '
                'The activity feed will show the time, tool, operation and outcome after you use a module. '
                'Sensitive inputs are not included.</div>',
                unsafe_allow_html=True,
            )
        st.markdown('</div>', unsafe_allow_html=True)

    with health_col:
        st.markdown('<div class="command-panel">', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-label">SESSION HEALTH</div>', unsafe_allow_html=True)
        st.markdown('<div class="command-panel-title">Operation outcomes</div>', unsafe_allow_html=True)
        h1, h2, h3 = st.columns(3)
        h1.metric("Success", successful)
        h2.metric("Rejected", rejected)
        h3.metric("Errors", failed)
        st.markdown(
            '<div style="margin-top:12px;padding:11px;border-radius:9px;background:rgba(28,45,68,.7);'
            'color:#9eb2ca;font-size:10px;line-height:1.7;">'
            'Rejected results may be expected, such as an invalid signature correctly failing verification. '
            'These counters are session-only, not organization-wide monitoring.</div>',
            unsafe_allow_html=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(
        '<div style="margin-top:16px;padding:13px 16px;border-left:3px solid #55e6d2;'
        'background:rgba(18,34,53,.65);color:#91a8c3;font-size:10px;line-height:1.7;">'
        '<b style="color:#dcecff;">CIPHERSCOPE AI · EDUCATIONAL SECURITY TOOLKIT</b><br>'
        'Dashboard analytics are based on actions and model results generated in this session. '
        'They are not live network telemetry or a production security monitoring service.'
        '</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# CLASSICAL CRYPTOGRAPHY
# ============================================================

def render_classical():
    tool = "Classical Cryptography"

    page_header(
        "classical",
        "CLASSICAL CRYPTOGRAPHY",
        "Classical Cryptography",
        "Encrypt and decrypt messages using six traditional cipher algorithms.",
    )

    algorithm = st.selectbox(
        "Choose algorithm",
        [
            "Caesar Cipher",
            "Vigenere Cipher",
            "Playfair Cipher",
            "Hill Cipher",
            "Affine Cipher",
            "Rail Fence Cipher",
        ],
        key="classical_algorithm",
    )
    operation = st.radio(
        "Operation", ["Encrypt", "Decrypt"],
        horizontal=True, key="classical_operation",
    )
    message = st.text_area("Your message", height=140, key="classical_message")

    key = None
    key_text = ""
    shift = affine_a = affine_b = rails = 0

    with st.container(border=True):
        st.markdown("**Algorithm settings**")

        if algorithm == "Caesar Cipher":
            shift = st.number_input("Shift key", 0, 25, 3)
        elif algorithm == "Vigenere Cipher":
            key = st.text_input("Keyword")
        elif algorithm == "Playfair Cipher":
            key = st.text_input("Playfair keyword")
        elif algorithm == "Hill Cipher":
            key_text = st.text_input("Four numbers separated by commas", "3,3,2,5")
            st.caption(
                "Matrix [a, b, c, d]. It must be invertible mod 26: "
                "gcd(ad − bc, 26) = 1."
            )
        elif algorithm == "Affine Cipher":
            a_col, b_col = st.columns(2)
            with a_col:
                affine_a = st.number_input("Key a", 1, 25, 5)
            with b_col:
                affine_b = st.number_input("Key b", 0, 25, 8)
            st.caption("Key a must be coprime with 26 (not even and not 13).")
        else:
            rails = st.number_input("Number of rails", 2, 10, 3)

    if st.button("Run cipher", type="primary", use_container_width=True):
        enc = operation == "Encrypt"
        label = f"{algorithm} · {operation}"

        if not message:
            st.warning("Please enter a message.")
        else:
            try:
                if algorithm == "Caesar Cipher":
                    fn = caesar_encrypt if enc else caesar_decrypt
                    result = fn(message, int(shift))

                elif algorithm == "Vigenere Cipher":
                    if not key or not key.isascii() or not key.isalpha():
                        raise ValueError("Enter an English alphabetic keyword.")
                    fn = vigenere_encrypt if enc else vigenere_decrypt
                    result = fn(message, key)

                elif algorithm == "Playfair Cipher":
                    if not key or not key.strip():
                        raise ValueError("Please enter a keyword.")
                    fn = playfair_encrypt if enc else playfair_decrypt
                    result = fn(message, key)

                elif algorithm == "Hill Cipher":
                    try:
                        hill_key = [int(x.strip()) for x in key_text.split(",")]
                    except ValueError:
                        raise ValueError("Enter four valid integers separated by commas.")
                    if len(hill_key) != 4:
                        raise ValueError("Hill key must contain exactly four numbers.")
                    det = (hill_key[0] * hill_key[3] - hill_key[1] * hill_key[2]) % 26
                    if math.gcd(det, 26) != 1:
                        raise ValueError(
                            f"This matrix is not invertible mod 26 (determinant "
                            f"= {det}, gcd with 26 must be 1). Try 3,3,2,5."
                        )
                    fn = hill_encrypt if enc else hill_decrypt
                    result = fn(message, hill_key)

                elif algorithm == "Affine Cipher":
                    if math.gcd(int(affine_a), 26) != 1:
                        raise ValueError(
                            f"Key a = {int(affine_a)} is not coprime with 26. "
                            "Valid values: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25."
                        )
                    fn = affine_encrypt if enc else affine_decrypt
                    result = fn(message, int(affine_a), int(affine_b))

                else:
                    fn = rail_fence_encrypt if enc else rail_fence_decrypt
                    result = fn(message, int(rails))

                st.session_state["classical_result"] = {"label": label, "text": result}
                log_activity(tool, label)

            except Exception as error:
                st.session_state.pop("classical_result", None)
                st.error(f"Operation failed: {error}")
                log_activity(tool, label, "Failed")

    saved = st.session_state.get("classical_result")
    if saved:
        st.success(f"Operation completed: {saved['label']}")
        st.markdown("**OUTPUT**")
        st.code(saved["text"])
        st.download_button(
            "Download output", saved["text"],
            file_name="classical_output.txt", key="classical_download",
        )


# ============================================================
# MODERN ENCRYPTION
# ============================================================

def _render_rsa():
    tool = "Modern Encryption"
    st.info("RSA uses a public key for encryption and a private key for decryption.")
    st.caption(
        "RSA can only encrypt short messages (about 190 bytes for a 2048-bit key "
        "with OAEP-SHA256). Real systems encrypt data with AES and use RSA only "
        "to protect that AES key."
    )

    if st.button("Generate RSA key pair"):
        private_key, public_key = generate_rsa_keys()
        st.session_state["rsa_public_key"] = public_key
        st.session_state["rsa_private_key"] = private_key
        st.session_state.pop("rsa_cipher_out", None)
        st.session_state.pop("rsa_plain_out", None)
        st.success("RSA keys generated.")
        log_activity(tool, "RSA key generation")

    if "rsa_public_key" not in st.session_state:
        return

    operation = st.radio(
        "Operation", ["Encrypt", "Decrypt"],
        horizontal=True, key="rsa_operation",
    )

    if operation == "Encrypt":
        message = st.text_area("Message", key="rsa_message")

        if st.button("Encrypt with RSA"):
            if not message:
                st.warning("Enter a message.")
            else:
                try:
                    ciphertext = rsa_encrypt(message, st.session_state["rsa_public_key"])
                    st.session_state["rsa_cipher_out"] = b64(ciphertext)
                    log_activity(tool, "RSA encryption")
                except ValueError:
                    st.error(
                        "Message is too long for this RSA key "
                        f"({len(message.encode('utf-8'))} bytes). "
                        "Use a shorter message (≈190 bytes max for 2048-bit OAEP)."
                    )
                    log_activity(tool, "RSA encryption", "Failed")
                except Exception as error:
                    st.error(f"Encryption failed: {error}")
                    log_activity(tool, "RSA encryption", "Failed")

        if "rsa_cipher_out" in st.session_state:
            st.success("Encryption complete.")
            st.code(st.session_state["rsa_cipher_out"])
    else:
        cipher = st.text_area("Base64 ciphertext", key="rsa_ciphertext_input")

        if st.button("Decrypt with RSA"):
            try:
                plaintext = rsa_decrypt(
                    base64.b64decode(cipher, validate=True),
                    st.session_state["rsa_private_key"],
                )
                st.session_state["rsa_plain_out"] = plaintext
                log_activity(tool, "RSA decryption")
            except Exception:
                st.session_state.pop("rsa_plain_out", None)
                st.error("Decryption failed. Check the ciphertext and current key pair.")
                log_activity(tool, "RSA decryption", "Failed")

        if "rsa_plain_out" in st.session_state:
            st.success("Decryption complete.")
            st.text_area("Plaintext", st.session_state["rsa_plain_out"],
                         disabled=True, key="rsa_plain_view")


def _render_symmetric(algorithm):
    tool = "Modern Encryption"
    is_aes = algorithm == "AES"
    p = "aes" if is_aes else "chacha"
    name = "AES-256-GCM" if is_aes else "ChaCha20-Poly1305"

    if is_aes:
        st.info(
            "AES-256-GCM: a fast symmetric block cipher in Galois/Counter Mode. "
            "It encrypts and authenticates the data, so any modification is detected."
        )
    else:
        st.info(
            "ChaCha20-Poly1305: a modern stream cipher with a Poly1305 "
            "authentication tag. Very fast on devices without AES hardware support."
        )

    enc, dec = st.tabs(["Encrypt", "Decrypt"])

    with enc:
        message = st.text_area("Message to encrypt", key=f"{p}_message")

        if st.button("Generate key and encrypt", key=f"{p}_encrypt_btn"):
            if not message:
                st.warning("Enter a message.")
            else:
                try:
                    key_bytes = generate_aes_key() if is_aes else generate_chacha_key()
                    data = (aes_encrypt if is_aes else chacha_encrypt)(message, key_bytes)
                    st.session_state[f"{p}_enc_out"] = {
                        "key": b64(key_bytes),
                        "nonce": data["nonce"],
                        "ciphertext": data["ciphertext"],
                    }
                    log_activity(tool, f"{name} encryption")
                except Exception as error:
                    st.error(f"Encryption failed: {error}")
                    log_activity(tool, f"{name} encryption", "Failed")

        out = st.session_state.get(f"{p}_enc_out")
        if out:
            st.success("Encryption completed.")
            st.caption("Save the key securely; it is required for decryption.")
            st.write("Key");        st.code(out["key"])
            st.write("Nonce");      st.code(out["nonce"])
            st.write("Ciphertext"); st.code(out["ciphertext"])

    with dec:
        key_text = st.text_input("Base64 key", key=f"{p}_key_input")
        nonce = st.text_input("Nonce", key=f"{p}_nonce_input")
        cipher = st.text_area("Ciphertext", key=f"{p}_ciphertext_input")

        if st.button("Decrypt message", key=f"{p}_decrypt_btn"):
            try:
                key_bytes = base64.b64decode(key_text, validate=True)
                fn = aes_decrypt if is_aes else chacha_decrypt
                plaintext = fn({"nonce": nonce, "ciphertext": cipher}, key_bytes)
                st.session_state[f"{p}_dec_out"] = plaintext
                log_activity(tool, f"{name} decryption")
            except Exception:
                st.session_state.pop(f"{p}_dec_out", None)
                st.error("Decryption failed. Check the key, nonce and ciphertext.")
                log_activity(tool, f"{name} decryption", "Failed")

        if f"{p}_dec_out" in st.session_state:
            st.success("Decryption completed.")
            st.text_area("Decrypted message", st.session_state[f"{p}_dec_out"],
                         disabled=True, key=f"{p}_dec_view")

def _render_des():
    tool = "Modern Encryption"
    p = "des"

    st.subheader("Data Encryption Standard (DES)")
    st.warning(
        "DES is a legacy encryption algorithm. Its short key makes it "
        "insecure for real-world protection. Use it for educational "
        "demonstrations only."
    )
    st.info(
        "DES uses a 64-bit key and CBC mode with PKCS7 padding. "
        "A random 8-byte IV is generated for every encryption."
    )

    enc, dec = st.tabs(["Encrypt", "Decrypt"])

    with enc:
        message = st.text_area("Message to encrypt", key="des_message")

        if st.button("Generate key and encrypt", key="des_encrypt_btn"):
            if not message:
                st.warning("Enter a message.")
            else:
                try:
                    key_bytes = generate_des_key()
                    data = des_encrypt(message, key_bytes)

                    st.session_state["des_enc_out"] = {
                        "key": b64(key_bytes),
                        "iv": data["iv"],
                        "ciphertext": data["ciphertext"],
                    }
                    log_activity(tool, "DES encryption")

                except Exception as error:
                    st.error(f"Encryption failed: {error}")
                    log_activity(tool, "DES encryption", "Failed")

        out = st.session_state.get("des_enc_out")

        if out:
            st.success("DES encryption completed.")
            st.caption("Save the key securely; it is required for decryption.")

            st.write("Key")
            st.code(out["key"])

            st.write("IV")
            st.code(out["iv"])

            st.write("Ciphertext")
            st.code(out["ciphertext"])

    with dec:
        key_text = st.text_input("Base64 DES key", key="des_key_input")
        iv = st.text_input("Base64 IV", key="des_iv_input")
        cipher = st.text_area("Ciphertext", key="des_ciphertext_input")

        if st.button("Decrypt message", key="des_decrypt_btn"):
            try:
                key_bytes = base64.b64decode(key_text, validate=True)

                plaintext = des_decrypt(
                    {"iv": iv, "ciphertext": cipher},
                    key_bytes,
                )

                st.session_state["des_dec_out"] = plaintext
                log_activity(tool, "DES decryption")

            except Exception:
                st.session_state.pop("des_dec_out", None)
                st.error(
                    "Decryption failed. Check the key, IV and ciphertext."
                )
                log_activity(tool, "DES decryption", "Failed")

        if "des_dec_out" in st.session_state:
            st.success("DES decryption completed.")
            st.text_area(
                "Decrypted message",
                st.session_state["des_dec_out"],
                disabled=True,
                key="des_dec_view",
            )
def _render_ecdh():
    tool = "Modern Encryption"
    st.subheader("X25519 key exchange")
    st.write(
        "Alice and Bob independently derive the same shared key "
        "using their private key and the other party's public key."
    )

    if st.button("Generate Alice and Bob keys"):
        try:
            apr, apu = generate_ecdh_keys()
            bpr, bpu = generate_ecdh_keys()
            ash = derive_shared_key(apr, bpu)
            bsh = derive_shared_key(bpr, apu)

            st.session_state["ecdh_demo"] = {
                "alice": serialize_public_key(apu),
                "bob": serialize_public_key(bpu),
                "ash": ash.hex(),
                "bsh": bsh.hex(),
                "match": ash == bsh,
            }
            st.session_state.pop("ecdh_msg_out", None)
            log_activity(tool, "X25519 key exchange")
        except Exception as error:
            st.error(f"ECDH failed: {error}")
            log_activity(tool, "X25519 key exchange", "Failed")

    data = st.session_state.get("ecdh_demo")
    if not data:
        return

    st.success("Key exchange completed.")
    left, right = st.columns(2)
    with left:
        st.markdown("**Alice public key**")
        st.code(data["alice"])
    with right:
        st.markdown("**Bob public key**")
        st.code(data["bob"])

    st.markdown("**Shared-key comparison**")
    x, y = st.columns(2)
    with x:
        st.caption("Alice")
        st.code(data["ash"])
    with y:
        st.caption("Bob")
        st.code(data["bsh"])

    st.success(
        "Both parties derived the same key."
        if data["match"] else "Shared keys do not match."
    )
    st.warning(
        "Educational demo: shared secrets are displayed for verification. "
        "Never expose them in production."
    )

    st.divider()
    st.markdown("**Use the shared key: Alice → Bob**")
    msg = st.text_input("Message from Alice to Bob", key="ecdh_msg")

    if st.button("Encrypt with Alice's key, decrypt with Bob's key"):
        if not msg:
            st.warning("Enter a message.")
        else:
            try:
                enc = aes_encrypt(msg, bytes.fromhex(data["ash"]))
                dec = aes_decrypt(enc, bytes.fromhex(data["bsh"]))
                st.session_state["ecdh_msg_out"] = {
                    "ciphertext": enc["ciphertext"], "plain": dec,
                }
                log_activity(tool, "X25519 shared-key messaging")
            except Exception as error:
                st.error(f"Could not use the shared key: {error}")
                log_activity(tool, "X25519 shared-key messaging", "Failed")

    out = st.session_state.get("ecdh_msg_out")
    if out:
        st.caption("Ciphertext sent over the network")
        st.code(out["ciphertext"])
        st.success(f"Bob decrypted: {out['plain']}")


def _render_elgamal():
    tool = "Modern Encryption"
    st.subheader("ElGamal encryption")
    st.info("Asymmetric encryption demonstration.")
    st.warning(
        "This is a textbook ElGamal implementation for learning. It is not "
        "authenticated and must not be used to protect real data."
    )

    if st.button("Generate ElGamal keys"):
        st.session_state["elgamal_keys"] = generate_elgamal_keys()
        st.session_state.pop("elgamal_ciphertext", None)
        st.session_state.pop("elgamal_plain", None)
        st.success("ElGamal keys generated.")
        log_activity(tool, "ElGamal key generation")

    if "elgamal_keys" not in st.session_state:
        st.warning("Generate ElGamal keys first.")
        return

    keys = st.session_state["elgamal_keys"]
    st.write("Public key")
    st.code(str(keys["public_key"]))

    message = st.text_area("Message to encrypt", key="elgamal_message")

    if st.button("Encrypt message", key="elgamal_encrypt_btn"):
        if not message:
            st.warning("Enter a message.")
        else:
            try:
                st.session_state["elgamal_ciphertext"] = elgamal_encrypt(
                    message, keys["public_key"], keys["p"], keys["g"],
                )
                st.session_state.pop("elgamal_plain", None)
                log_activity(tool, "ElGamal encryption")
            except Exception as error:
                st.error(f"Encryption failed: {error}")
                log_activity(tool, "ElGamal encryption", "Failed")

    if "elgamal_ciphertext" in st.session_state:
        st.success("Encrypted.")
        st.code(str(st.session_state["elgamal_ciphertext"]))

        if st.button("Decrypt message", key="elgamal_decrypt_btn"):
            try:
                c1, c2 = st.session_state["elgamal_ciphertext"]
                st.session_state["elgamal_plain"] = elgamal_decrypt(
                    c1, c2, keys["private_key"], keys["p"],
                )
                log_activity(tool, "ElGamal decryption")
            except Exception as error:
                st.error(f"Decryption failed: {error}")
                log_activity(tool, "ElGamal decryption", "Failed")

    if "elgamal_plain" in st.session_state:
        st.success("Decrypted message")
        st.code(st.session_state["elgamal_plain"])


def render_modern():
    page_header(
        "modern",
        "MODERN CRYPTOGRAPHY",
        "Modern Encryption",
        "Explore authenticated encryption, public-key cryptography and key exchange.",
    )

    algorithm = st.selectbox(
        "Algorithm",
        ["AES", "DES", "RSA", "ChaCha20-Poly1305", "ECDH", "ElGamal"],
        key="modern_algorithm",
    )

    if algorithm == "RSA":
        _render_rsa()
    elif algorithm == "DES":
        _render_des()
    elif algorithm in ("AES", "ChaCha20-Poly1305"):
        _render_symmetric(algorithm)
    elif algorithm == "ECDH":
        _render_ecdh()
    else:
        _render_elgamal()


# ============================================================
# HASHING
# ============================================================

def render_hashing():
    page_header(
        "hashing",
        "MESSAGE INTEGRITY",
        "SHA-256 Hashing",
        "Generate a fixed-length digital fingerprint for any text.",
    )

    message = st.text_area("Enter message", height=150, key="hash_message")

    if st.button("Generate SHA-256 hash", type="primary"):
        if not message:
            st.warning("Please enter a message.")
        else:
            st.session_state["hash_result"] = sha256_hash(message)
            log_activity("Hashing", "SHA-256")

    if "hash_result" in st.session_state:
        st.success("Hash generated.")
        st.code(st.session_state["hash_result"])
        st.caption(
            "SHA-256 produces a 256-bit one-way hash. "
            "It is not encryption and cannot be reversed."
        )


# ============================================================
# DIGITAL SIGNATURE
# ============================================================

def render_signature():
    tool = "Digital Signature"

    page_header(
        "signature",
        "AUTHENTICITY & INTEGRITY",
        "Digital Signature",
        "Sign messages and verify their authenticity with three algorithms.",
    )

    algorithm = st.selectbox(
        "Signature algorithm",
        ["RSA-PSS", "ECDSA", "Ed25519"],
        key="signature_algorithm",
    )

    funcs = {
        "RSA-PSS": (generate_signature_keys, sign_message, verify_signature),
        "ECDSA": (generate_ecdsa_keys, ecdsa_sign_message, ecdsa_verify_signature),
        "Ed25519": (generate_ed25519_keys, ed25519_sign_message, ed25519_verify_signature),
    }
    generate_keys, sign, verify = funcs[algorithm]

    st.info(f"Selected algorithm: {algorithm}")

    if st.button("Generate signature key pair"):
        private_key, public_key = generate_keys()
        st.session_state["signature_private_key"] = private_key
        st.session_state["signature_public_key"] = public_key
        st.session_state["signature_algorithm_used"] = algorithm
        st.session_state.pop("digital_signature", None)
        st.session_state.pop("verify_result", None)
        st.success("Signature keys generated.")
        log_activity(tool, f"{algorithm} key generation")

    ready = (
        st.session_state.get("signature_algorithm_used") == algorithm
        and "signature_private_key" in st.session_state
    )
    if not ready:
        st.warning("Generate keys for the selected algorithm first.")
        return

    operation = st.radio(
        "Operation", ["Sign message", "Verify signature"],
        horizontal=True, key="signature_operation",
    )

    if operation == "Sign message":
        message = st.text_area("Message to sign", key="sign_message")

        if st.button("Create digital signature"):
            if not message.strip():
                st.warning("Enter a message.")
            else:
                try:
                    signature = sign(message, st.session_state["signature_private_key"])
                    st.session_state["digital_signature"] = b64(signature)
                    log_activity(tool, f"{algorithm} signing")
                except Exception as error:
                    st.error(f"Signing failed: {error}")
                    log_activity(tool, f"{algorithm} signing", "Failed")

        if "digital_signature" in st.session_state:
            st.success("Signature created.")
            st.code(st.session_state["digital_signature"])
            st.caption("Save the signature to verify the message later.")
    else:
        message = st.text_area("Original message", key="verify_message")
        signature_text = st.text_area("Base64 signature", key="verify_signature")

        if st.button("Verify digital signature"):
            if not message.strip() or not signature_text.strip():
                st.warning("Enter both message and signature.")
            else:
                try:
                    signature = base64.b64decode(signature_text, validate=True)
                    valid = verify(message, signature, st.session_state["signature_public_key"])
                    st.session_state["verify_result"] = bool(valid)
                    if valid:
                        log_activity(tool, f"{algorithm} verification · valid")
                    else:
                        log_activity(tool, f"{algorithm} verification · invalid", "Rejected")
                except Exception as error:
                    st.session_state.pop("verify_result", None)
                    st.error(f"Verification error: {error}")
                    log_activity(tool, f"{algorithm} verification", "Failed")

        result = st.session_state.get("verify_result")
        if result is True:
            st.success("Valid signature — message is authentic.")
        elif result is False:
            st.error("Invalid signature — message may have been modified.")


# ============================================================
# AI PHISHING DETECTOR
# ============================================================

def _render_phishing_analysis(item):
    analysis = item["analysis"]

    if analysis["predicted_label"] == "phishing":
        st.error("⚠️ Potential phishing / spam detected.")
    else:
        st.success("✓ Likely legitimate message.")

    st.metric("Phishing score", f'{analysis["phishing_score"] * 100:.1f}%')
    st.caption(
        f"Selected algorithm: {item['model']}. "
        "This is an experimental model estimate, "
        "not a guarantee that a message is safe."
    )

    st.divider()
    st.subheader("🔍 Threat Intelligence & Explainability")
    st.write("Understand which words influenced the AI prediction.")

    explanation = analysis["explanation"]
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🚨 Phishing Indicators")
        terms = explanation["phishing_indicators"]
        if terms:
            for t in terms:
                st.markdown(f"- **{t['word']}** — Impact: `{t['impact']}`")
        else:
            st.info("No strong phishing indicators found.")

    with col2:
        st.markdown("#### ✅ Legitimate Indicators")
        terms = explanation["legitimate_indicators"]
        if terms:
            for t in terms:
                st.markdown(f"- **{t['word']}** — Impact: `{t['impact']}`")
        else:
            st.info("No strong legitimate indicators found.")

    st.caption(
        "Impact values represent relative model contributions, "
        "not probabilities or proof of malicious intent."
    )


def render_phishing():
    tool = "AI Phishing Detector"

    page_header(
        "phishing",
        "MACHINE LEARNING",
        "AI Phishing Detector",
        "Evaluate three machine-learning models and analyze a message for phishing indicators.",
    )

    st.info(
        "The detector uses the project's email dataset and compares "
        "Logistic Regression, Naive Bayes and Linear SVM."
    )

    # On a single page the models must not be trained on every page load,
    # so training starts only when the user asks for it (then it is cached).
    if not st.session_state.get("phishing_ready"):
        st.caption("Training the models can take a moment, so it starts on demand.")
        if st.button("Load dataset and train models", type="primary", key="phishing_load"):
            st.session_state["phishing_ready"] = True
            st.rerun()
        return

    try:
        with st.spinner("Loading dataset and training models. This may take a moment..."):
            models, results = get_phishing_models()
        st.session_state["phishing_model_results"] = results.copy()

        st.success("Models are ready.")

        best_model_name = results.loc[results["F1 Score"].idxmax(), "Model"]
        best_row = results[results["Model"] == best_model_name].iloc[0]

        metrics = [
            ("Best model", best_model_name),
            ("Accuracy", f'{best_row["Accuracy"]:.2%}'),
            ("Precision", f'{best_row["Precision"]:.2%}'),
            ("F1 score", f'{best_row["F1 Score"]:.2%}'),
        ]
        for col, (label, value) in zip(st.columns(4), metrics):
            with col:
                st.metric(label, value)

        st.caption(
            "Best model is chosen by F1 on the evaluation split. For a rigorous "
            "comparison, use cross-validation or a separate validation set."
        )

        st.subheader("Model comparison")
        st.dataframe(
            results.style.format({
                "Accuracy": "{:.2%}", "Precision": "{:.2%}",
                "Recall": "{:.2%}", "F1 Score": "{:.2%}",
            }),
            use_container_width=True,
            hide_index=True,
        )

        st.subheader("Confusion matrix")
        matrix_model = st.selectbox(
            "Inspect model", results["Model"].tolist(), key="confusion_matrix_model",
        )
        row = results[results["Model"] == matrix_model].iloc[0]

        cm = pd.DataFrame(
            [
                [int(row["True Negative"]), int(row["False Positive"])],
                [int(row["False Negative"]), int(row["True Positive"])],
            ],
            index=["Actual legitimate", "Actual phishing"],
            columns=["Predicted legitimate", "Predicted phishing"],
        )
        st.dataframe(cm, use_container_width=True)
        st.caption(
            "TN: correctly identified legitimate · FP: legitimate flagged · "
            "FN: phishing missed · TP: correctly detected phishing."
        )

        st.divider()
        st.subheader("Analyze an email")

        selected_model = st.selectbox(
            "AI algorithm",
            list(models.keys()),
            index=list(models.keys()).index(best_model_name),
            key="phishing_model_select",
        )
        message = st.text_area(
            "Paste email or message", height=170,
            placeholder="Paste the message you want to inspect...",
            key="phishing_message",
        )

        if st.button("Analyze message", type="primary", key="phishing_analyze"):
            if not message.strip():
                st.warning("Enter a message first.")
            else:
                try:
                    analysis = predict_message(models[selected_model], message)
                    st.session_state["phishing_analysis"] = {
                        "model": selected_model, "analysis": analysis,
                    }
                    log_activity(tool, f"{selected_model} email analysis")
                except Exception as error:
                    st.session_state.pop("phishing_analysis", None)
                    st.error(f"Analysis failed: {error}")
                    log_activity(tool, f"{selected_model} email analysis", "Failed")

        if "phishing_analysis" in st.session_state:
            _render_phishing_analysis(st.session_state["phishing_analysis"])

    except Exception as error:
        st.session_state["phishing_ready"] = False
        st.error(f"AI model error: {error}")
        log_activity(tool, "Model loading", "Failed")


# ============================================================
# PASSWORD SECURITY
# ============================================================

def render_password():
    tool = "Password Security"

    page_header(
        "password",
        "CREDENTIAL PROTECTION",
        "Password Security",
        "Hash and verify passwords using PBKDF2-HMAC-SHA256 or Argon2id.",
    )

    algorithm = st.selectbox(
        "Hashing algorithm",
        ["PBKDF2-HMAC-SHA256", "Argon2id"],
        key="password_algorithm",
    )
    password = st.text_input("Password", type="password", key="password_input")

    if st.button("Hash password", type="primary"):
        if not password:
            st.warning("Enter a password.")
        else:
            try:
                result = (
                    hash_password_pbkdf2(password)
                    if algorithm == "PBKDF2-HMAC-SHA256"
                    else hash_password_argon2(password)
                )
                st.session_state["password_hash_result"] = result
                st.session_state["password_algorithm_used"] = algorithm
                st.session_state.pop("password_verify_result", None)
                log_activity(tool, f"{algorithm} password hashing")
            except Exception as error:
                st.error(f"Hashing failed: {error}")
                log_activity(tool, f"{algorithm} password hashing", "Failed")

    if "password_hash_result" not in st.session_state:
        return

    result = st.session_state["password_hash_result"]
    st.success("Password hash generated.")

    if st.session_state["password_algorithm_used"] == "PBKDF2-HMAC-SHA256":
        a, b_col = st.columns(2)
        with a:
            st.caption("Salt");  st.code(result["salt"])
        with b_col:
            st.caption("Hash");  st.code(result["hash"])
    else:
        st.code(result)

    st.divider()
    st.subheader("Verify password")
    verify_password = st.text_input(
        "Password to verify", type="password", key="verify_password_input",
    )

    if st.button("Verify password"):
        if not verify_password:
            st.warning("Enter a password.")
        elif st.session_state["password_algorithm_used"] != algorithm:
            st.warning("Choose the same algorithm used to create the hash.")
        else:
            try:
                valid = (
                    verify_password_pbkdf2(verify_password, result)
                    if algorithm == "PBKDF2-HMAC-SHA256"
                    else verify_password_argon2(verify_password, result)
                )
                st.session_state["password_verify_result"] = bool(valid)
                if valid:
                    log_activity(tool, "Password verification · valid")
                else:
                    log_activity(tool, "Password verification · invalid", "Rejected")
            except Exception as error:
                st.error(f"Verification error: {error}")
                log_activity(tool, "Password verification", "Failed")

    verdict = st.session_state.get("password_verify_result")
    if verdict is True:
        st.success("Password verified successfully.")
    elif verdict is False:
        st.error("Incorrect password.")


# ============================================================
# MALICIOUS URL DETECTION
# ============================================================

def render_url():
    tool = "Malicious URL Detection"

    page_header(
        "url",
        "WEB THREAT ANALYSIS",
        "Malicious URL Detection",
        "Inspect URL characteristics and identify potentially suspicious links.",
    )

    st.warning(
        "Educational rule-based analysis only. "
        "A low-risk result does not guarantee that a URL is safe."
    )

    url = st.text_input("URL to analyze", placeholder="https://example.com", key="url_input")

    if st.button("Analyze URL", type="primary"):
        if not url.strip():
            st.warning("Enter a URL.")
        else:
            try:
                st.session_state["url_result"] = analyze_url(url)
                log_activity(tool, "URL risk analysis")
            except Exception as error:
                st.session_state.pop("url_result", None)
                st.error(f"URL analysis failed: {error}")
                log_activity(tool, "URL risk analysis", "Failed")

    result = st.session_state.get("url_result")
    if not result:
        return

    a, b_col = st.columns([1, 2])
    with a:
        st.metric("Risk score", f'{result["risk_score"]}/100')
    with b_col:
        if result["label"] == "High Risk":
            st.error("High risk URL detected")
        elif result["label"] == "Suspicious":
            st.warning("Suspicious URL")
        else:
            st.success("Low risk URL")

    st.subheader("Risk factors")
    if result["reasons"]:
        for reason in result["reasons"]:
            st.write(f"• {reason}")
    else:
        st.write("No suspicious indicators were detected.")

    with st.expander("View extracted URL features"):
        st.json(result["features"])


# ============================================================
# ATTACK DEMONSTRATIONS
# ============================================================

def _tamper_b64(value: str, index: int) -> str:
    raw = bytearray(base64.b64decode(value))
    if not raw:
        raise ValueError("Value is empty.")
    raw[index] ^= 1
    return b64(bytes(raw))


def _run_aes_tampering(message):
    """Return (original_ciphertext, plaintext, rows) for several scenarios."""
    key = generate_aes_key()
    wrong_key = generate_aes_key()
    encrypted = aes_encrypt(message, key)

    plain = aes_decrypt(encrypted, key)

    scenarios = [
        ("Flip first ciphertext bit",
         {**encrypted, "ciphertext": _tamper_b64(encrypted["ciphertext"], 0)}, key),
        ("Flip last byte (authentication tag area)",
         {**encrypted, "ciphertext": _tamper_b64(encrypted["ciphertext"], -1)}, key),
        ("Modify the nonce",
         {**encrypted, "nonce": _tamper_b64(encrypted["nonce"], 0)}, key),
        ("Decrypt with a wrong key", encrypted, wrong_key),
    ]

    rows = []
    for name, data, k in scenarios:
        try:
            aes_decrypt(data, k)
            rows.append({"Scenario": name, "Result": "❌ Accepted (not detected)"})
        except Exception:
            rows.append({"Scenario": name, "Result": "✅ Rejected by AES-GCM"})

    return encrypted["ciphertext"], plain, rows


def _caesar_tamper_demo(message):
    cipher = caesar_encrypt(message, 3)
    tampered = ("Z" if cipher[0] != "Z" else "Y") + cipher[1:]
    return cipher, tampered, caesar_decrypt(tampered, 3)


def render_attacks():
    tool = "Attack Demonstrations"

    page_header(
        "attacks",
        "SECURITY LAB",
        "Attack Demonstrations",
        "Explore selected cryptographic attacks and defensive mechanisms.",
    )

    tab1, tab2, tab3 = st.tabs([
        "Caesar brute force", "Frequency analysis", "AES-GCM tampering",
    ])

    # -------------------- CAESAR BRUTE FORCE --------------------
    with tab1:
        st.subheader("Caesar cipher brute force")
        st.write("Try all 25 possible Caesar cipher keys.")

        ciphertext = st.text_input(
            "Encrypted message", placeholder="Khoor Zruog", key="brute_force_input",
        )

        if st.button("Run brute force", key="brute_force_button"):
            if not ciphertext.strip():
                st.warning("Enter an encrypted message.")
            else:
                try:
                    results = caesar_brute_force(ciphertext)
                    st.session_state["brute_force_rows"] = [
                        {"Key": r["key"], "Decrypted candidate": r["text"]}
                        for r in results
                    ]
                    log_activity(tool, "Caesar brute force")
                except Exception as error:
                    st.error(f"Brute force failed: {error}")
                    log_activity(tool, "Caesar brute force", "Failed")

        if "brute_force_rows" in st.session_state:
            st.success("All 25 possible keys were tested.")
            st.dataframe(
                st.session_state["brute_force_rows"],
                use_container_width=True, hide_index=True,
            )

    # -------------------- FREQUENCY ANALYSIS --------------------
    with tab2:
        st.subheader("Letter frequency analysis")

        text = st.text_area("Text to analyze", key="frequency_input")

        if st.button("Analyze frequency", key="frequency_button"):
            if not text.strip():
                st.warning("Enter some text.")
            else:
                try:
                    st.session_state["frequency_result"] = frequency_analysis(text)
                    log_activity(tool, "Letter frequency analysis")
                except Exception as error:
                    st.error(f"Analysis failed: {error}")
                    log_activity(tool, "Letter frequency analysis", "Failed")

        frequencies = st.session_state.get("frequency_result")
        if frequencies is not None:
            rows = [
                {"Letter": l, "Count": d["count"], "Frequency (%)": d["percentage"]}
                for l, d in frequencies.items() if d["count"] > 0
            ]
            if rows:
                chart_df = pd.DataFrame({
                    "Letter": list(ENGLISH_FREQ.keys()),
                    "Your text (%)": [
                        float(frequencies.get(l, {}).get("percentage", 0) or 0)
                        for l in ENGLISH_FREQ
                    ],
                    "Typical English (%)": list(ENGLISH_FREQ.values()),
                }).set_index("Letter")

                st.bar_chart(chart_df)
                st.caption(
                    "If the text's distribution resembles typical English, it is likely "
                    "plaintext or a transposition cipher. A shifted or flat pattern "
                    "suggests a substitution cipher such as Caesar."
                )
                st.dataframe(rows, use_container_width=True, hide_index=True)
            else:
                st.info("No English letters were found.")

    # -------------------- AES-GCM TAMPERING --------------------
    with tab3:
        st.subheader("AES-GCM tampering attack")
        st.write(
            "Modify encrypted data in several ways and observe how authenticated "
            "encryption rejects every attempt."
        )

        demo_message = st.text_input(
            "Original message", value="My secret message", key="aes_tampering_input",
        )

        if st.button("Run tampering demo", key="aes_tampering_button"):
            if not demo_message:
                st.warning("Enter a message.")
            else:
                try:
                    cipher, plain, rows = _run_aes_tampering(demo_message)
                    st.session_state["aes_tamper_out"] = {
                        "cipher": cipher, "plain": plain, "rows": rows,
                        "caesar": _caesar_tamper_demo(demo_message),
                    }
                    log_activity(tool, "AES-GCM tampering demonstration")
                except Exception as error:
                    st.session_state.pop("aes_tamper_out", None)
                    st.error(f"Demo failed: {error}")
                    log_activity(tool, "AES-GCM tampering demonstration", "Failed")

        out = st.session_state.get("aes_tamper_out")
        if out:
            st.success("Message encrypted and decrypted correctly.")
            st.caption("Original ciphertext")
            st.code(out["cipher"])
            st.write(f"Decrypted: **{out['plain']}**")

            st.markdown("**Tampering scenarios**")
            st.dataframe(out["rows"], use_container_width=True, hide_index=True)

            st.markdown("**Comparison: Caesar cipher has no integrity protection**")
            c_cipher, c_tampered, c_plain = out["caesar"]
            st.code(
                f"Ciphertext:          {c_cipher}\n"
                f"Tampered ciphertext: {c_tampered}\n"
                f"Decrypted result:    {c_plain}"
            )
            st.warning(
                "Caesar silently returns altered text with no error, while "
                "AES-GCM refuses to decrypt modified data."
            )


# ============================================================
# SESSION ACTIVITY (bottom of the page, so it is always current)
# ============================================================

def render_activity():
    page_header(
        "activity",
        "SESSION OVERVIEW",
        "Session activity",
        "A live summary of everything you tried during this session.",
    )

    activity = get_activity_log()
    total = len(activity)
    tools_used = len({i["Tool"] for i in activity})
    ok = sum(i["Status"] == "Success" for i in activity)
    rejected = sum(i["Status"] == "Rejected" for i in activity)
    failed = sum(i["Status"] == "Failed" for i in activity)

    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Operations", total, help="Operations recorded in this session")
    m2.metric("Tools explored", tools_used, help="Distinct toolkit sections used")
    m3.metric("Successful", ok)
    m4.metric("Rejected", rejected, help="Correct negative results, e.g. an invalid signature")
    m5.metric("Errors", failed, help="Operations that raised an error")

    st.markdown("### Recent operations")
    if activity:
        st.dataframe(pd.DataFrame(activity), use_container_width=True, hide_index=True)
        if st.button("Clear session history", key="clear_activity"):
            st.session_state["activity_log"] = []
            st.rerun()
    else:
        st.info("Your session is clear. Try any tool above and it will show up here.")

    st.caption("Privacy note: the activity log stores only timestamps, tool names, operation labels and status. It does not store messages, passwords, keys or ciphertext. Data is limited to the current Streamlit session.")
    st.markdown("<div style='background:rgba(18,168,157,.08);border:1px solid rgba(77,225,210,.2);border-radius:12px;padding:13px 16px;color:#b8cbdc;font-size:12px'>🔒 <b style='color:#58e4d5'>Educational use:</b> This toolkit demonstrates security concepts and is not a substitute for a production security system.</div>", unsafe_allow_html=True)


# ============================================================
# PROFESSIONAL SIDEBAR NAVIGATION
# ============================================================

PAGE_OPTIONS = {
    "Overview": "⌂  Overview",
    "Classical Cryptography": "🔐  Classical Cryptography",
    "Modern Encryption": "⚡  Modern Encryption",
    "Hashing": "#️⃣  Hashing",
    "Digital Signature": "✍️  Digital Signature",
    "AI Phishing Detector": "🧠  AI Phishing Detector",
    "Password Security": "🛡️  Password Security",
    "Malicious URL Detection": "🔎  Malicious URL Detection",
    "Attack Demonstrations": "⚔️  Attack Demonstrations",
    "Session Activity": "📊  Session Activity",
}

# Apply Mission Control navigation before the sidebar radio widget is instantiated.

with st.sidebar:
    st.markdown(
        '<div style="display:flex;align-items:center;gap:11px;margin:2px 0 18px">'
        '<div style="width:42px;height:42px;display:flex;align-items:center;justify-content:center;'
        'border-radius:13px;background:linear-gradient(135deg,#0d9b9d,#6558bd);'
        'box-shadow:0 8px 22px rgba(18,173,171,.18);font-size:22px">⌘</div>'
        '<div><div style="font-size:19px;font-weight:900;color:#f1f6ff;letter-spacing:-.6px">'
        'CipherScope <span style="color:#55e6d2">AI</span></div>'
        '<div style="font-size:9px;letter-spacing:2px;color:#8ea4bf;margin-top:2px">SECURITY WORKSPACE</div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="height:1px;background:#293f59;margin:10px 0 15px"></div>',
        unsafe_allow_html=True,
    )
    selected_page = st.radio(
        "WORKSPACE NAVIGATION",
        list(PAGE_OPTIONS.keys()),
        format_func=lambda page: PAGE_OPTIONS[page],
        key="workspace_page",
        label_visibility="visible",
    )
    st.markdown(
        '<div style="height:1px;background:#293f59;margin:18px 0"></div>'
        '<div style="background:linear-gradient(145deg,#152941,#101a2b);'
        'border:1px solid #2b4560;border-radius:13px;padding:13px">'
        '<div style="font-size:10px;font-weight:800;color:#55e6d2;letter-spacing:1.5px">EDUCATIONAL LAB</div>'
        '<div style="font-size:11px;color:#9db0c8;line-height:1.7;margin-top:7px">'
        'Python · Streamlit<br>Cryptography · Machine Learning</div></div>',
        unsafe_allow_html=True,
    )
    st.caption("CipherScope AI · v1.0")


# ============================================================
# SINGLE WORKSPACE VIEW
# ============================================================

if selected_page == "Overview":
    render_hero()
elif selected_page == "Classical Cryptography":
    render_classical()
elif selected_page == "Modern Encryption":
    render_modern()
elif selected_page == "Hashing":
    render_hashing()
elif selected_page == "Digital Signature":
    render_signature()
elif selected_page == "AI Phishing Detector":
    render_phishing()
elif selected_page == "Password Security":
    render_password()
elif selected_page == "Malicious URL Detection":
    render_url()
elif selected_page == "Attack Demonstrations":
    render_attacks()
elif selected_page == "Session Activity":
    render_activity()

st.markdown(
    "<div style='text-align:center;color:#71869f;font-size:10px;"
    "letter-spacing:1.4px;padding:30px 0 5px'>"
    "CIPHERSCOPE AI&nbsp; · &nbsp;CRYPTOGRAPHY & AI SECURITY TOOLKIT&nbsp; · &nbsp;EDUCATIONAL USE"
    "</div>",
    unsafe_allow_html=True,
)
