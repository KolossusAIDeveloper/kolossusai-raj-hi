import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Hi", page_icon="👋", layout="centered")

# Theme persistence via localStorage
theme_js = """
<script>
(function() {
    const STORAGE_KEY = 'hi-app-theme';
    const saved = localStorage.getItem(STORAGE_KEY);
    let theme = saved;
    if (!theme) {
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        theme = prefersDark ? 'dark' : 'light';
    }
    document.documentElement.setAttribute('data-theme', theme);
    window.__currentTheme = theme;
    window.__themeStorageKey = STORAGE_KEY;
})();
</script>
"""
components.html(theme_js, height=0)

# Initialize session state
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

def toggle_theme():
    st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"

is_dark = st.session_state.theme == "dark"

# Inject CSS for both themes
light_css = """
    --bg-color: #f8f9fa;
    --card-bg: #ffffff;
    --text-primary: #1a1a2e;
    --text-secondary: #4a4a6a;
    --accent-color: #6c63ff;
    --accent-hover: #574fd6;
    --border-color: #e0e0f0;
    --toggle-bg: #e8e8f8;
    --wave-color: #6c63ff;
"""
dark_css = """
    --bg-color: #0f0f1a;
    --card-bg: #1a1a2e;
    --text-primary: #f0f0ff;
    --text-secondary: #a0a0c0;
    --accent-color: #7c6fff;
    --accent-hover: #9d94ff;
    --border-color: #2a2a45;
    --toggle-bg: #252540;
    --wave-color: #7c6fff;
"""

theme_vars = dark_css if is_dark else light_css

st.markdown(f"""
<style>
:root {{
    {theme_vars}
}}

[data-testid="stAppViewContainer"] {{
    background-color: var(--bg-color) !important;
}}

[data-testid="stHeader"] {{
    background-color: var(--bg-color) !important;
}}

.main-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 20px;
    background: var(--card-bg);
    border-bottom: 1px solid var(--border-color);
    border-radius: 12px;
    margin-bottom: 24px;
}}

.app-title {{
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--accent-color);
    letter-spacing: 0.05em;
}}

.hero-card {{
    background: var(--card-bg);
    border: 1px solid var(--border-color);
    border-radius: 20px;
    padding: 60px 40px;
    text-align: center;
    margin: 20px auto;
    max-width: 600px;
}}

.wave-emoji {{
    font-size: 5rem;
    margin-bottom: 20px;
    display: block;
    animation: wave 1.5s ease-in-out infinite;
}}

@keyframes wave {{
    0%, 100% {{ transform: rotate(0deg); }}
    25% {{ transform: rotate(20deg); }}
    75% {{ transform: rotate(-10deg); }}
}}

.hi-title {{
    font-size: 3.5rem;
    font-weight: 800;
    color: var(--text-primary);
    margin: 0 0 12px 0;
    line-height: 1.1;
}}

.hi-subtitle {{
    font-size: 1.15rem;
    color: var(--text-secondary);
    margin-bottom: 32px;
    line-height: 1.6;
}}

.accent-text {{
    color: var(--accent-color);
}}

.stButton > button {{
    background: var(--accent-color) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 10px 28px !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    cursor: pointer !important;
    transition: background 0.2s ease !important;
}}

.stButton > button:hover {{
    background: var(--accent-hover) !important;
}}

.theme-label {{
    color: var(--text-secondary);
    font-size: 0.85rem;
    text-align: center;
    margin-top: 4px;
}}

.footer-text {{
    color: var(--text-secondary);
    font-size: 0.8rem;
    text-align: center;
    margin-top: 40px;
    padding-top: 20px;
    border-top: 1px solid var(--border-color);
}}

p, h1, h2, h3, label, div {{
    color: var(--text-primary) !important;
}}
</style>
""", unsafe_allow_html=True)

# Persist theme to localStorage when changed
persist_js = f"""
<script>
(function() {{
    const STORAGE_KEY = 'hi-app-theme';
    localStorage.setItem(STORAGE_KEY, '{st.session_state.theme}');
}})();
</script>
"""
components.html(persist_js, height=0)

# Header
toggle_icon = "☀️" if is_dark else "🌙"
toggle_label = "Light" if is_dark else "Dark"

col1, col2 = st.columns([5, 1])
with col1:
    st.markdown('<div class="app-title">✨ Hi App</div>', unsafe_allow_html=True)
with col2:
    if st.button(f"{toggle_icon}", help=f"Switch to {toggle_label} mode", on_click=toggle_theme):
        pass

st.markdown(f'<div class="theme-label">{toggle_label} mode</div>', unsafe_allow_html=True)

# Hero card
st.markdown("""
<div class="hero-card">
    <span class="wave-emoji">👋</span>
    <h1 class="hi-title">Hi, There!</h1>
    <p class="hi-subtitle">
        Welcome to <span class="accent-text">Hi App</span> — a simple, friendly greeting.<br>
        We're glad you're here!
    </p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer-text">
    Made with ❤️ · Hi App
</div>
""", unsafe_allow_html=True)
