"""Intentionally bugged version for EdgeMind AI Part 2.

The file contains three obvious bugs to fix one by one:
1. Generate Summary clears the form and shows no summary.
2. Project / Site Name is accepted when blank.
3. Drainage Condition and Attention Level are swapped.

Run:
    pip install streamlit
    streamlit run jkr_site_observation_bugged.py
"""
from datetime import date
from html import escape
import streamlit as st

st.set_page_config(page_title="JKR Site Observation Summary — Debug Lab", page_icon="🛠️", layout="centered")

st.markdown("""
<style>
.stApp{background:#f4f4f5}.block-container{max-width:900px;padding-top:2rem;padding-bottom:3rem}
.header{background:#171717;border-bottom:6px solid #ffd400;border-radius:16px;padding:1.6rem 1.8rem;margin-bottom:1.25rem;box-shadow:0 8px 20px rgba(0,0,0,.1)}
.header h1{color:white;margin:0;font-size:2rem}.header p{color:#d4d4d4;margin:.5rem 0 0}
.badge{display:inline-block;background:#ffd400;color:#111;font-weight:800;border-radius:999px;padding:.28rem .72rem;margin-bottom:.9rem}
.notice{background:#fff9cc;border:1px solid #d6b800;border-left:7px solid #ffd400;border-radius:12px;padding:1rem 1.15rem;margin-bottom:1.25rem}
div[data-testid="stForm"]{background:white;border:1px solid #d4d4d4;border-radius:16px;padding:1.35rem;box-shadow:0 8px 22px rgba(0,0,0,.06)}
div[data-testid="stFormSubmitButton"]>button{background:#ffd400;color:#111;border:1px solid #111;font-weight:800;min-height:2.9rem;border-radius:9px}
.summary{background:white;border:1px solid #d4d4d4;border-top:7px solid #ffd400;border-radius:16px;padding:1.4rem 1.5rem;margin-top:1.4rem;box-shadow:0 8px 22px rgba(0,0,0,.07)}
.summary h2{margin-top:0;color:#171717}.row{display:grid;grid-template-columns:220px 1fr;gap:.8rem;padding:.7rem 0;border-bottom:1px solid #eee}.label{font-weight:750}.value{color:#404040;white-space:pre-wrap;overflow-wrap:anywhere}
.disclaimer{background:#fff9cc;border-left:5px solid #ffd400;padding:.9rem 1rem;margin-top:1.2rem;font-weight:750}
@media(max-width:650px){.row{grid-template-columns:1fr;gap:.25rem}.header h1{font-size:1.55rem}}
</style>
""", unsafe_allow_html=True)


def validate(project_name: str, notes: str) -> list[str]:
    errors = []
    # Project / Site Name validation is intentionally missing.
    if not notes.strip():
        errors.append("Observation Notes are required.")
    return errors


def make_summary(project_name: str, inspection_date, drainage_condition: str, notes: str, attention_level: str) -> dict[str, str]:
    return {
        "project_name": project_name.strip() or "Not provided",
        "inspection_date": inspection_date.strftime("%d %B %Y"),
        # These two values are intentionally swapped.
        "drainage_condition": attention_level,
        "observation_notes": notes.strip(),
        "attention_level": drainage_condition,
    }


def render_summary(summary: dict[str, str]) -> None:
    st.markdown(f"""
    <div class="summary">
      <h2>Generated Site Observation Summary</h2>
      <div class="row"><div class="label">Project / Site Name</div><div class="value">{escape(summary['project_name'])}</div></div>
      <div class="row"><div class="label">Inspection Date</div><div class="value">{escape(summary['inspection_date'])}</div></div>
      <div class="row"><div class="label">Drainage Condition</div><div class="value">{escape(summary['drainage_condition'])}</div></div>
      <div class="row"><div class="label">Observation Notes</div><div class="value">{escape(summary['observation_notes'])}</div></div>
      <div class="row"><div class="label">Attention Level</div><div class="value">{escape(summary['attention_level'])}</div></div>
      <div class="disclaimer">Generated summary pending professional verification.</div>
    </div>
    """, unsafe_allow_html=True)


def wrong_generate_action() -> None:
    """Intentionally clears the form instead of generating the report."""
    st.session_state.project_name = ""
    st.session_state.inspection_date = date.today()
    st.session_state.drainage_condition = "Good"
    st.session_state.observation_notes = ""
    st.session_state.attention_level = "Routine Documentation"
    st.session_state.generated_summary = None


def correct_generate_action() -> None:
    """This function exists for later debugging but is not connected to the button."""
    errors = validate(st.session_state.project_name, st.session_state.observation_notes)
    if errors:
        st.session_state.generated_summary = None
        st.session_state.pending_errors = errors
        return

    st.session_state.pending_errors = []
    st.session_state.generated_summary = make_summary(
        st.session_state.project_name,
        st.session_state.inspection_date,
        st.session_state.drainage_condition,
        st.session_state.observation_notes,
        st.session_state.attention_level,
    )


for key, value in {
    "project_name": "",
    "inspection_date": date.today(),
    "drainage_condition": "Good",
    "observation_notes": "",
    "attention_level": "Routine Documentation",
    "generated_summary": None,
    "pending_errors": [],
}.items():
    if key not in st.session_state:
        st.session_state[key] = value

st.markdown("""
<div class="header">
  <div class="badge">Part 2 — Debug the Vibe</div>
  <h1>JKR Site Observation Summary</h1>
  <p>Intentional-bug training page for non-developer vibe coders.</p>
</div>
<div class="notice"><strong>Training objective:</strong> Test the page carefully, identify one problem at a time, provide evidence, request a controlled correction, and retest.</div>
""", unsafe_allow_html=True)

with st.form("site_observation_form"):
    st.subheader("Site Observation Form")
    st.text_input("Project / Site Name *", key="project_name", placeholder="Enter project or site name")
    st.date_input("Inspection Date *", key="inspection_date")
    st.selectbox("Drainage Condition *", ["Good", "Partially Obstructed", "Poor", "Damaged", "No Drainage Observed", "Unable to Assess"], key="drainage_condition")
    st.text_area("Observation Notes *", key="observation_notes", placeholder="Describe the visible site condition.", height=130)
    st.selectbox("Attention Level *", ["Routine Documentation", "Further Review Suggested", "Priority Review Suggested", "Unable to Determine"], key="attention_level")
    st.form_submit_button("Generate Summary", type="primary", use_container_width=True, on_click=wrong_generate_action)

for error in st.session_state.pending_errors:
    st.error(error)

if st.session_state.generated_summary is not None:
    render_summary(st.session_state.generated_summary)
