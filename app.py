import streamlit as st
from generator import generate_submission

st.set_page_config(
    page_title="Candidate Submission Writer",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 Candidate Submission Writer")
st.caption("Generate client-ready candidate submissions in 10 seconds.")
st.divider()

# --- Inputs ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Candidate CV**")
with col2:
    st.button("🔜 Scrape from Job Board", disabled=True, help="Coming soon")

cv = st.text_area(
    label="cv_input",
    placeholder="Paste the candidate's CV here...",
    height=220,
    label_visibility="collapsed"
)

st.markdown("&nbsp;", unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("**Job Description**")
with col4:
    st.button("🔜 Scrape JD from URL", disabled=True, help="Coming soon")

jd = st.text_area(
    label="jd_input",
    placeholder="Paste the job description here...",
    height=220,
    label_visibility="collapsed"
)

st.markdown("&nbsp;", unsafe_allow_html=True)

# --- Generate Button ---
generate_clicked = st.button("✍️ Generate Submission", type="primary", use_container_width=True)

# --- Session State ---
if "writeup" not in st.session_state:
    st.session_state.writeup = ""
if "email" not in st.session_state:
    st.session_state.email = ""
if "variation" not in st.session_state:
    st.session_state.variation = 0

# --- Generate Logic ---
if generate_clicked:
    if not cv.strip():
        st.error("Please paste a candidate CV before generating.")
    elif not jd.strip():
        st.error("Please paste a job description before generating.")
    else:
        with st.spinner("Writing submission..."):
            result = generate_submission(cv, jd, variation=0)
            st.session_state.writeup = result["writeup"]
            st.session_state.email = result["email"]
            st.session_state.variation = 0

# --- Output ---
if st.session_state.writeup:
    st.divider()

    # Submission Writeup
    st.markdown("### 📝 Submission Writeup")
    st.markdown(
        f"""
        <div style="
            background-color: #f9f9f9;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 20px 24px;
            font-size: 1rem;
            line-height: 1.8;
            color: #1a1a1a;
        ">
            {st.session_state.writeup.replace(chr(10), '<br>')}
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("&nbsp;", unsafe_allow_html=True)
    with st.expander("📋 Copy writeup text"):
        st.code(st.session_state.writeup, language=None)
    if st.button("🔄 Regenerate Writeup", use_container_width=True):
        if not cv.strip() or not jd.strip():
            st.error("CV and JD required to regenerate.")
        else:
            with st.spinner("Regenerating..."):
                st.session_state.variation += 1
                result = generate_submission(cv, jd, variation=st.session_state.variation)
                st.session_state.writeup = result["writeup"]
                st.session_state.email = result["email"]
                st.rerun()

    st.markdown("&nbsp;", unsafe_allow_html=True)

    # Email Draft
    st.markdown("### 📧 Email Draft")
    st.markdown(
        f"""
        <div style="
            background-color: #f9f9f9;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 20px 24px;
            font-size: 1rem;
            line-height: 1.8;
            color: #1a1a1a;
            white-space: pre-wrap;
        ">
            {st.session_state.email.replace(chr(10), '<br>')}
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("&nbsp;", unsafe_allow_html=True)
    with st.expander("📋 Copy email text"):
        st.code(st.session_state.email, language=None)
    if st.button("🔄 Regenerate Email", use_container_width=True):
        if not cv.strip() or not jd.strip():
            st.error("CV and JD required to regenerate.")
        else:
            with st.spinner("Regenerating..."):
                st.session_state.variation += 1
                result = generate_submission(cv, jd, variation=st.session_state.variation)
                st.session_state.writeup = result["writeup"]
                st.session_state.email = result["email"]
                st.rerun()

# --- Footer ---
st.divider()
st.markdown(
    """
    <div style='text-align: center; color: grey; font-size: 0.85em;'>
        Built by <a href='https://kenrahu.com' target='_blank'>Rahul Kendale</a> · AI Audit & Transformation Partner<br>
        <a href='https://calendly.com/kendale-rahul/30min' target='_blank'>📅 Book a free AI audit</a>
    </div>
    """,
    unsafe_allow_html=True
)
