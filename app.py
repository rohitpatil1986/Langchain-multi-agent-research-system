import streamlit as st
from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain
)

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

    /* Main application */
    .main {
        padding-top: 1rem;
    }

    /* Header */
    .hero {
        padding: 2rem 2rem 1.5rem 2rem;
        border-radius: 18px;
        background: linear-gradient(
            135deg,
            #0f172a 0%,
            #1e3a8a 50%,
            #2563eb 100%
        );
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 8px 30px rgba(0,0,0,0.15);
    }

    .hero h1 {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        font-weight: 700;
    }

    .hero p {
        font-size: 1.05rem;
        opacity: 0.9;
        margin-bottom: 0;
    }

    /* Step cards */
    .step-card {
        padding: 1rem;
        border-radius: 12px;
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        text-align: center;
        min-height: 120px;
    }

    .step-number {
        font-size: 1.5rem;
        font-weight: 700;
    }

    .step-title {
        font-weight: 600;
        margin-top: 0.3rem;
    }

    .step-description {
        font-size: 0.8rem;
        color: #64748b;
    }

    /* Result cards */
    .result-card {
        padding: 1.5rem;
        border-radius: 14px;
        border: 1px solid #e2e8f0;
        background: white;
        box-shadow: 0 3px 15px rgba(0,0,0,0.05);
        margin-bottom: 1rem;
    }

    /* Status */
    .success-box {
        padding: 1rem;
        border-radius: 12px;
        background-color: #ecfdf5;
        border: 1px solid #a7f3d0;
        color: #065f46;
    }

    /* Buttons */
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        font-weight: 600;
        padding: 0.65rem 1rem;
    }

    /* Text areas */
    textarea {
        border-radius: 10px !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #f8fafc;
    }

    /* Remove excessive top padding */
    .block-container {
        padding-top: 2rem;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "research_state" not in st.session_state:
    st.session_state.research_state = None

if "research_running" not in st.session_state:
    st.session_state.research_running = False


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero">

    <h1>🔬 AI Research Assistant</h1>

    <p>
        Search the web, analyze reliable sources, extract deep content,
        generate a research report and perform AI-based review.
    </p>

</div>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## ⚙️ Research Settings")

    topic = st.text_area(
        "Research Topic",
        placeholder=(
            "Example:\n"
            "Impact of Generative AI on Banking in Saudi Arabia"
        ),
        height=150
    )

    st.markdown("---")

    st.markdown("### 🧠 Research Pipeline")

    st.markdown("""
    **1. 🔎 Search Agent**

    Finds recent and reliable information.

    **2. 📖 Reader Agent**

    Selects and analyzes relevant sources.

    **3. ✍️ Writer Agent**

    Creates a structured research report.

    **4. 🧐 Critic Agent**

    Reviews the report and provides feedback.
    """)

    st.markdown("---")

    st.caption("Powered by LangChain + Streamlit")


# ============================================================
# MAIN INPUT
# ============================================================

st.markdown("## 🎯 Start Your Research")

col1, col2 = st.columns([5, 1])

with col1:

    main_topic = st.text_input(
        "What would you like to research?",
        value=topic,
        placeholder="Enter a research topic...",
        label_visibility="collapsed"
    )

with col2:

    research_button = st.button(
        "🚀 Research",
        type="primary"
    )


# ============================================================
# PIPELINE DISPLAY
# ============================================================

st.markdown("### 🔄 Research Pipeline")

step_cols = st.columns(4)

steps = [
    ("1", "🔎", "Search", "Find reliable sources"),
    ("2", "📖", "Reader", "Analyze source content"),
    ("3", "✍️", "Writer", "Generate report"),
    ("4", "🧐", "Critic", "Review report")
]

for col, step in zip(step_cols, steps):

    number, icon, title, description = step

    with col:

        st.markdown(
            f"""
            <div class="step-card">
                <div class="step-number">
                    {icon}
                </div>
                <div class="step-title">
                    {title}
                </div>
                <div class="step-description">
                    {description}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# RESEARCH PIPELINE
# ============================================================

if research_button:

    if not main_topic.strip():

        st.warning("⚠️ Please enter a research topic first.")

        st.stop()

    st.session_state.research_running = True

    state = {}

    # --------------------------------------------------------
    # STEP 1 - SEARCH
    # --------------------------------------------------------

    st.markdown("---")

    with st.status(
        "🔎 Step 1 — Search Agent is working...",
        expanded=True
    ) as status:

        try:

            search_agent = build_search_agent()

            search_result = search_agent.invoke({
                "messages": [
                    (
                        "user",
                        f"Find recent, reliable and detailed information about: {main_topic}"
                    )
                ]
            })

            state["search_results"] = (
                search_result["messages"][-1].content
            )

            st.success("Search completed successfully.")

            with st.expander("🔎 View Search Results"):

                st.markdown(state["search_results"])

            status.update(
                label="✅ Step 1 — Search completed",
                state="complete"
            )

        except Exception as e:

            status.update(
                label="❌ Step 1 — Search failed",
                state="error"
            )

            st.error(f"Search agent failed: {str(e)}")

            st.stop()


    # --------------------------------------------------------
    # STEP 2 - READER
    # --------------------------------------------------------

    with st.status(
        "📖 Step 2 — Reader Agent is analyzing sources...",
        expanded=True
    ) as status:

        try:

            reader_agent = build_reader_agent()

            reader_result = reader_agent.invoke({
                "messages": [
                    (
                        "user",
                        f"""
                        Based on the following search result about
                        '{main_topic}', pick the most relevant URL
                        and scrape it for deeper content.

                        Search results:

                        {state["search_results"][:800]}
                        """
                    )
                ]
            })

            state["scrap_content"] = (
                reader_result["messages"][-1].content
            )

            st.success("Source analysis completed.")

            with st.expander("📖 View Scraped Content"):

                st.markdown(state["scrap_content"])

            status.update(
                label="✅ Step 2 — Reader completed",
                state="complete"
            )

        except Exception as e:

            status.update(
                label="❌ Step 2 — Reader failed",
                state="error"
            )

            st.error(f"Reader agent failed: {str(e)}")

            st.stop()


    # --------------------------------------------------------
    # STEP 3 - WRITER
    # --------------------------------------------------------

    with st.status(
        "✍️ Step 3 — Writer Agent is creating the report...",
        expanded=True
    ) as status:

        try:

            research_combined = (
                f"SEARCH RESULTS:\n"
                f"{state['search_results']}\n\n"
                f"DETAILED SCRAPED CONTENT:\n"
                f"{state['scrap_content']}"
            )

            state["report"] = writer_chain.invoke({
                "topic": main_topic,
                "research": research_combined
            })

            st.success("Research report generated.")

            status.update(
                label="✅ Step 3 — Report generated",
                state="complete"
            )

        except Exception as e:

            status.update(
                label="❌ Step 3 — Writer failed",
                state="error"
            )

            st.error(f"Writer chain failed: {str(e)}")

            st.stop()


    # --------------------------------------------------------
    # STEP 4 - CRITIC
    # --------------------------------------------------------

    with st.status(
        "🧐 Step 4 — Critic Agent is reviewing the report...",
        expanded=True
    ) as status:

        try:

            state["feedback"] = critic_chain.invoke({
                "report": state["report"]
            })

            st.success("Report review completed.")

            status.update(
                label="✅ Step 4 — Critic completed",
                state="complete"
            )

        except Exception as e:

            status.update(
                label="❌ Step 4 — Critic failed",
                state="error"
            )

            st.error(f"Critic chain failed: {str(e)}")

            st.stop()


    # Save result
    st.session_state.research_state = state
    st.session_state.research_running = False

    st.success(
        "🎉 Research completed successfully!"
    )


# ============================================================
# DISPLAY FINAL RESULTS
# ============================================================

if st.session_state.research_state:

    state = st.session_state.research_state

    st.markdown("---")

    st.markdown("## 📊 Research Results")

    tabs = st.tabs([
        "📝 Final Report",
        "🧐 Critic Review",
        "🔎 Search Results",
        "📖 Source Content"
    ])


    # --------------------------------------------------------
    # FINAL REPORT
    # --------------------------------------------------------

    with tabs[0]:

        st.markdown(
            "### 📝 Research Report"
        )

        st.markdown(
            f"""
            <div class="result-card">

            {state["report"]}

            </div>
            """,
            unsafe_allow_html=True
        )


    # --------------------------------------------------------
    # CRITIC
    # --------------------------------------------------------

    with tabs[1]:

        st.markdown(
            "### 🧐 AI Critic Review"
        )

        st.markdown(
            f"""
            <div class="result-card">

            {state["feedback"]}

            </div>
            """,
            unsafe_allow_html=True
        )


    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------

    with tabs[2]:

        st.markdown(
            "### 🔎 Search Results"
        )

        st.markdown(
            state["search_results"]
        )


    # --------------------------------------------------------
    # SCRAPED CONTENT
    # --------------------------------------------------------

    with tabs[3]:

        st.markdown(
            "### 📖 Detailed Source Content"
        )

        st.markdown(
            state["scrap_content"]
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748b; padding:1rem;">
        <small>
            AI Research Assistant • Search → Read → Write → Critic
        </small>
    </div>
    """,
    unsafe_allow_html=True
)