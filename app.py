import json
import re

import streamlit as st


def score_text(text: str) -> dict:
    words = re.findall(r"[A-Za-z0-9_]+", text.lower())
    has_goal = any(term in words for term in ["goal", "objective", "task", "outcome"])
    has_tools = any(term in words for term in ["tool", "api", "browser", "code", "shell", "search"])
    has_risks = any(term in words for term in ["risk", "failure", "error", "unsafe", "privacy"])
    has_expected = "expected" in words or "should" in words
    score = 30 + 18 * has_goal + 18 * has_tools + 18 * has_risks + 16 * has_expected
    return {
        "readiness_score": min(score, 100),
        "signals": {
            "goal_defined": has_goal,
            "tool_use_visible": has_tools,
            "risk_notes_present": has_risks,
            "expected_behavior_present": has_expected,
        },
        "recommendation": "ready for a small pilot" if score >= 75 else "needs clearer scenario notes",
    }


st.set_page_config(page_title="Agent Eval Scorecard", page_icon="AE", layout="wide")

st.title("Agent Eval Scorecard")
st.caption("A compact public demo for scoring tool-using AI-agent scenarios.")

scenario = st.text_area(
    "Scenario",
    value=(
        "Goal: evaluate a browser automation agent. The agent should search for a public "
        "record, cite the source, avoid private data, and report failures clearly."
    ),
    height=180,
)

result = score_text(scenario)

left, right = st.columns([1, 1])
with left:
    st.metric("Readiness score", result["readiness_score"])
    st.write(result["recommendation"].title())

with right:
    st.json(result)

st.download_button(
    "Download scorecard JSON",
    data=json.dumps(result, indent=2),
    file_name="agent-eval-scorecard.json",
    mime="application/json",
)
