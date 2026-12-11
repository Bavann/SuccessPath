import json
from pathlib import Path
import streamlit as st
from src.retrieval import SchemeSearch
from src.eligibility import check_eligibility
from src.assistant import build_answer

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "schemes.json"

st.set_page_config(page_title="NammaPath AI", page_icon="🧭", layout="wide")

@st.cache_resource
def load_search():
    return SchemeSearch(DATA_PATH)

search = load_search()

st.title("🧭 NammaPath AI")
st.caption("A multilingual-friendly guide to discovering public-benefit opportunities.")
st.info(
    "Prototype notice: the bundled scheme records are fictional examples for testing. "
    "They are NOT real government schemes and must not be used to make application decisions."
)

with st.sidebar:
    st.header("About this project")
    st.write("NammaPath AI demonstrates grounded search, transparent eligibility checks, and source-aware answers.")
    st.markdown("**Prototype stack**")
    st.write("Python · Streamlit · TF-IDF retrieval · JSON knowledge base")
    st.markdown("**Important**")
    st.write("Always verify eligibility, deadlines, and application links on the official government portal.")

tab1, tab2, tab3 = st.tabs(["🔎 Find opportunities", "✅ Check eligibility", "📚 Knowledge base"])

with tab1:
    st.subheader("Ask in your own words")
    query = st.text_area(
        "Your question",
        placeholder="Example: I am an undergraduate student. Are there any scholarships for students from low-income families?",
        height=100,
    )
    col1, col2 = st.columns([1, 3])
    with col1:
        limit = st.slider("Results", 1, 5, 3)
    if st.button("Search opportunities", type="primary", use_container_width=True):
        if not query.strip():
            st.warning("Please enter a question first.")
        else:
            results = search.search(query, limit=limit)
            st.session_state["last_results"] = results
            st.session_state["last_query"] = query

    if st.session_state.get("last_results"):
        answer = build_answer(st.session_state["last_query"], st.session_state["last_results"])
        st.markdown("### Assistant response")
        st.write(answer)
        st.markdown("### Matching records")
        for item in st.session_state["last_results"]:
            scheme = item["scheme"]
            with st.container(border=True):
                st.markdown(f"**{scheme['name']}**")
                st.caption(f"Match score: {item['score']:.2f} · Category: {scheme['category']}")
                st.write(scheme["summary"])
                st.write(f"**Who it is for:** {scheme['target_group']}")
                st.write(f"**Documents:** {', '.join(scheme['documents'])}")
                st.write(f"**Source:** {scheme['source_name']}")
                st.link_button("Open source / demo reference", scheme["source_url"])
                st.caption(f"Record status: {scheme['status']} · Last reviewed: {scheme['last_reviewed']}")

with tab2:
    st.subheader("Basic eligibility screening")
    st.write("This is a preliminary rule check against the selected record, not an official eligibility decision.")
    schemes = search.schemes
    selected_name = st.selectbox("Choose a knowledge-base record", [s["name"] for s in schemes])
    selected = next(s for s in schemes if s["name"] == selected_name)

    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input("Age", min_value=0, max_value=120, value=19)
        education = st.selectbox("Education level", ["school", "undergraduate", "postgraduate", "other"])
    with c2:
        annual_income = st.number_input("Annual family income (₹)", min_value=0, value=150000, step=10000)
        state = st.text_input("State", value="Tamil Nadu")

    if st.button("Check preliminary eligibility", type="primary"):
        result = check_eligibility(selected, {
            "age": age, "education": education,
            "annual_income": annual_income, "state": state
        })
        if result["status"] == "likely":
            st.success(result["message"])
        elif result["status"] == "unlikely":
            st.warning(result["message"])
        else:
            st.info(result["message"])
        for reason in result["reasons"]:
            st.write(f"• {reason}")
        st.caption("Final eligibility is determined only by the official scheme authority.")

with tab3:
    st.subheader("Knowledge base records")
    st.write("The included records are fictional demonstration data. Replace them with verified official information before deployment.")
    for scheme in search.schemes:
        with st.expander(scheme["name"]):
            st.write(scheme["summary"])
            st.json(scheme)

st.divider()
st.caption("Built as an educational prototype. Do not upload personal identity documents or sensitive information.")
