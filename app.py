import streamlit as st
import streamlit.components.v1 as components

TARGET_URL = "https://officeleave.streamlit.app/"

st.set_page_config(
    page_title="སྤྱི་ཁྱབ་རྩིས་ཞིབ་ལས་ཁང་། | OAG Leave & Tour System",
    page_icon="📅",
    layout="centered",
)

# 1. Instant automatic top-window redirect (works on desktop & mobile browsers)
components.html(
    f"""
    <script>
        try {{
            window.top.location.replace("{TARGET_URL}");
        }} catch (e) {{
            window.open("{TARGET_URL}", "_top");
        }}
    </script>
    <meta http-equiv="refresh" content="0; url={TARGET_URL}">
    """,
    height=0,
)

# 2. Clean 1-tap fallback button (for strict iOS/Android home-screen webviews that block auto-popups)
st.markdown(
    """
    <div style="text-align: center; padding-top: 2rem;">
        <h2>སྤྱི་ཁྱབ་རྩིས་ཞིབ་ལས་ཁང་།</h2>
        <h4>OAG Leave & Official Tour Management System 2.0</h4>
        <p style="color: #555;">🔄 Redirecting you to the upgraded OAG Leave & Tour Portal...</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.link_button(
    "🚀 Open OAG Leave & Tour System 2.0 (གུང་གསེང་དང་ཕྱོགས་བསྐྱོད་མཉན་ཆས། ༢་༠ )",
    TARGET_URL,
    type="primary",
    use_container_width=True,
)
