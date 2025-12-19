import streamlit as st
import pandas as pd
import sys

# 1. Page Configuration
st.set_page_config(page_title="Bharosa Loan Provider", layout="wide", page_icon="💰")

# 2. Page Navigation Logic
if 'page' not in st.session_state:
    st.session_state.page = "Home"
if 'apps' not in st.session_state:
    st.session_state.apps = []

def navigate(p):
    st.session_state.page = p

# 3. CSS for "Exact Image" Look (image_724f0a.jpg)
st.markdown("""
    <style>
    /* Dark Theme Base */
    .stApp { background-color: #0e1117; color: #ffffff; font-family: 'Inter', sans-serif; }
    
    /* Sidebar styling like the image */
    section[data-testid="stSidebar"] {
        background-color: #111827 !important;
        border-right: 2px solid #1e3a8a !important;
        box-shadow: 10px 0px 30px rgba(0,0,0,0.5);
    }
    
    /* LB Logo in Sidebar */
    .sidebar-logo {
        font-size: 50px; font-weight: 900; color: #facc15;
        text-align: center; margin-top: 20px; text-shadow: 0px 0px 10px #facc15;
    }

    /* Input Field Labels - Neon Blue & Dark */
    label { color: #60a5fa !important; font-weight: bold; font-size: 0.9rem; letter-spacing: 1px; }

    /* Glassmorphism Cards with Blue Borders (image_71d007.png) */
    .glass-card {
        background: rgba(255, 255, 255, 0.02);
        padding: 30px; border-radius: 25px;
        border: 1px solid rgba(59, 130, 246, 0.4);
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        text-align: center; transition: 0.3s;
    }
    .glass-card:hover { border-color: #3b82f6; background: rgba(59, 130, 246, 0.05); }

    /* Circular Icon Container */
    .icon-circle {
        background: #111827; width: 70px; height: 70px;
        border-radius: 50%; display: flex; align-items: center;
        justify-content: center; margin: 0 auto 15px;
        font-size: 32px; border: 3px solid #3b82f6;
        box-shadow: 0px 0px 15px rgba(59, 130, 246, 0.5);
    }

    /* Buttons Style */
    .stButton>button {
        background: #1f2937 !important; color: white !important;
        border: 1px solid #374151 !important; border-radius: 12px !important;
        padding: 10px 20px !important; transition: 0.3s;
    }
    .stButton>button:hover { border-color: #facc15 !important; color: #facc15 !important; }
    </style>
    """, unsafe_allow_html=True)

# 4. SIDEBAR (Same Layout as image_724f0a.jpg)
with st.sidebar:
    st.markdown('<div class="sidebar-logo">LB</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Navigation Buttons
    if st.button("🏠 Home Dashboard", use_container_width=True): navigate("Home")
    if st.button("📝 Apply for Loan", use_container_width=True): navigate("Apply")
    if st.button("📊 EMI Calculator", use_container_width=True): navigate("EMI")
    if st.button("🔄 Check Status", use_container_width=True): navigate("Status")
    
    st.markdown("<br><br><br>---", unsafe_allow_html=True)
    st.markdown('<div style="background:rgba(59,130,246,0.1); padding:15px; border-radius:15px; border:1px solid #3b82f6; text-align:center; color:#60a5fa;">👤 Active: Mangesh</div>', unsafe_allow_html=True)

# 5. MAIN CONTENT LOGIC
if st.session_state.page == "Home":
    st.markdown("<h1 style='text-align: center; color: #facc15;'>🟡 Bharosa Loan Dashboard 🟡</h1>", unsafe_allow_html=True)
    
    # Hero Section like Image
    st.markdown("""
        <div style='background: linear-gradient(90deg, #1e3a8a, #3b82f6); padding:40px; border-radius:25px; text-align:center; margin-bottom:30px;'>
            <h2 style='color:white; margin:0;'>Sapne Sach Karein. Abhi Loan Lein!</h2>
        </div>
    """, unsafe_allow_html=True)
    
    # Loan Cards (Matches image_71d007.png)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="glass-card"><div class="icon-circle">🏠</div><h3>Home Loan</h3><p style="color:#60a5fa;">Interest 8.5%</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="glass-card"><div class="icon-circle">🚗</div><h3>Car Loan</h3><p style="color:#60a5fa;">Interest 9.0%</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="glass-card"><div class="icon-circle">🏃</div><h3>Personal Loan</h3><p style="color:#60a5fa;">Interest 10.5%</p></div>', unsafe_allow_html=True)

elif st.session_state.page == "Apply":
    st.markdown("<h2 style='color:#facc15;'>🚀 Apply for New Loan</h2>", unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        with st.form("apply_form"):
            st.text_input("FULL NAME", value="Mangesh")
            st.selectbox("LOAN CATEGORY", ["Home Loan", "Car Loan", "Personal Loan"])
            st.number_input("REQUIRED AMOUNT (₹)", min_value=10000)
            if st.form_submit_button("Submit My Application"):
                st.balloons()
                st.success("Mangesh ji, application receive ho gayi!")
        st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.page == "EMI":
    st.markdown("<h2 style='color:#facc15;'>📊 EMI Calculator</h2>", unsafe_allow_html=True)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c1, c2 = st.columns([1, 1])
    with c1:
        p = st.number_input("Principal Amount", value=500000)
        r = st.slider("Interest Rate (%)", 5.0, 20.0, 9.5)
        t = st.slider("Tenure (Years)", 1, 30, 5)
        m_r = r / (12 * 100)
        m_t = t * 12
        emi = (p * m_r * (1 + m_r)**m_t) / ((1 + m_r)**m_t - 1)
        st.markdown(f"<div style='background:#10b981; padding:20px; border-radius:15px;'><h3>Monthly EMI: ₹{round(emi, 2):,}</h3></div>", unsafe_allow_html=True)
    with c2:
        # Simple Visual Representation since Plotly had errors
        st.markdown("<br><br><b>Payment Breakup</b>", unsafe_allow_html=True)
        st.write(f"Principal: ₹{p:,}")
        st.write(f"Total Interest: ₹{round((emi*m_t)-p, 2):,}")
    st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.page == "Status":
    st.markdown("<h2 style='color:#facc15;'>🔄 Check Status</h2>", unsafe_allow_html=True)
    st.info("Currently viewing Status Dashboard for Mangesh.")
    st.table(pd.DataFrame({"Loan ID": ["L-9921"], "Type": ["Home Loan"], "Status": ["Under Review"]}))