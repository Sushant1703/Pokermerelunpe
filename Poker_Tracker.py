import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Poker Tracker | Welcome",
    page_icon="♠️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Dark green background */
    .stApp {
        background-color: #1a4d2e;
    }
    
    /* Main title styling */
    .main-title {
        text-align: center;
        color: #ffffff;
        font-size: 3em;
        font-weight: 700;
        margin-bottom: 0.3em;
        letter-spacing: -0.02em;
    }
    
    /* Subtitle styling */
    .subtitle {
        text-align: center;
        color: #d1d5db;
        font-size: 1.2em;
        font-weight: 400;
        margin-bottom: 3em;
        letter-spacing: 0.01em;
    }
    
    /* Feature cards - subtle red boxes */
    .feature-card {
        background: #7f1d1d;
        border: 2px solid #991b1b;
        padding: 2em;
        border-radius: 16px;
        text-align: center;
        height: 100%;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        background: #991b1b;
        box-shadow: 0 8px 20px rgba(127, 29, 29, 0.4);
        transform: translateY(-4px);
    }
    
    .feature-icon {
        font-size: 2.5em;
        margin-bottom: 0.5em;
    }
    
    .feature-title {
        color: #ffffff;
        font-size: 1.3em;
        font-weight: 600;
        margin-bottom: 0.5em;
    }
    
    .feature-desc {
        color: #fca5a5;
        font-size: 1em;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)

# Main title with custom styling
st.markdown('<h1 class="main-title">Poker Chip Tracker</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Manage poker balances and track player earnings</p>', unsafe_allow_html=True)

# Hero section with columns
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
    <div style='background: #7f1d1d; 
                border: 2px solid #991b1b;
                padding: 2.5em; border-radius: 20px; text-align: center;
                box-shadow: 0 8px 20px rgba(127, 29, 29, 0.3);'>
        <h2 style='margin: 0; color: #ffffff; font-weight: 600;'>Track. Play. Win.</h2>
        <p style='margin-top: 1em; font-size: 1.1em; color: #fca5a5;'>
            Manage poker chip balances and player earnings across multiple games.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Feature cards in columns
st.markdown("<h2 style='text-align: center; color: #ffffff; font-weight: 600; margin: 2em 0 1.5em 0;'>Key Features</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>👥</div>
        <div class='feature-title'>Player Management</div>
        <div class='feature-desc'>Add players and track buy-ins with real-time balance updates.</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>💸</div>
        <div class='feature-title'>Chip Transfers</div>
        <div class='feature-desc'>Record chip transfers with automatic balance calculations.</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='feature-card'>
        <div class='feature-icon'>🏆</div>
        <div class='feature-title'>Leaderboard</div>
        <div class='feature-desc'>View all-time statistics and track winners across games.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Navigation section with buttons
st.markdown("<h2 style='text-align: center; color: #ffffff; font-weight: 600; margin: 2em 0 1.5em 0;'>Get Started</h2>", unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns([1, 1, 0.5, 1, 1])

with col2:
    if st.button("🏠 Home", use_container_width=True, type="primary"):
        st.switch_page("pages/1_Home.py")

with col4:
    if st.button("🏆 Leaderboard", use_container_width=True, type="secondary"):
        st.switch_page("pages/2_Leaderboard.py")

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style='text-align: center; color: #d1d5db; padding: 2em; 
            border-top: 1px solid #4ade80; margin-top: 3em;'>
    <p style='font-size: 0.95em;'>Navigate to Home to start tracking your game</p>
    <p style='margin-top: 0.5em; opacity: 0.5;'>♠️ ♥️ ♣️ ♦️</p>
</div>
""", unsafe_allow_html=True)
