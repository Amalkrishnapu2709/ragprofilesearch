import streamlit as st
from backend.main import search

st.set_page_config(page_title="RAG Profile Search", page_icon="🔎", layout="wide")

# ---- Custom CSS ----
st.markdown("""
<style>
    body {
        background-color: #0d0d0d !important;
    }

    .main-container {
        max-width: 900px;
        margin: auto;
    }

    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        border-radius: 15px;
        backdrop-filter: blur(8px);
        transition: 0.2s ease;
        margin-bottom: 15px;
    }

    .glass-card:hover {
        transform: translateY(-4px);
        border-color: #4d8dff;
        box-shadow: 0 0 10px rgba(77, 141, 255, 0.4);
    }

    .skill-badge {
        display: inline-block;
        padding: 6px 12px;
        margin: 3px;
        background: rgba(77, 141, 255, 0.15);
        border-radius: 20px;
        font-size: 13px;
        border: 1px solid rgba(77, 141, 255, 0.3);
        color: #dbe4ff;
    }

    .search-input input {
        padding: 16px !important;
        border-radius: 12px !important;
        font-size: 18px !important;
        border: 1px solid #555 !important;
    }

    h1, h2, h3, p, label {
        color: #e6e6e6 !important;
    }

</style>
""", unsafe_allow_html=True)


# ---- Main Title ----
st.markdown("<div class='main-container'>", unsafe_allow_html=True)
st.title("🔎 AI-Powered RAG Profile Search")


st.markdown("💡 Try searches like:")
st.code("python django developer\nreact frontend engineer\ndata science intern", language="markdown")

# ---- Search Bar ----
query = st.text_input(
    "",
    placeholder="Search by skill, role, technology…",
    key="search",
    help="Example: Python backend engineer",
    label_visibility="collapsed"
)

# ---- Search Button ----
search_button = st.button("Search 🔍")

if search_button and query.strip():
    with st.spinner("Finding best matching profiles…"):
        results = search(query)

    st.subheader(f"Results for **{query}**")
    
    if not results:
        st.warning("No matching profiles found.")
    else:
        st.markdown(f"### 🔥 {len(results)} top matches")

        # ---- Loop Results UI ----
        for r in results:
            st.markdown(
                f"""
                <div class="glass-card">
                    <h3>{r['name']}</h3>
                    <p><b>Experience:</b> {r['experience']}</p>
                    <p><b>Skills:</b></p>
                """,
                unsafe_allow_html=True
            )

            skills = r["skills"].split(",")
            for s in skills:
                st.markdown(
                    f"<span class='skill-badge'>{s.strip()}</span>",
                    unsafe_allow_html=True
                )

            st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
