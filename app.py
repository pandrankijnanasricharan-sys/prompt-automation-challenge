"""Streamlit dashboard for the SAFEPATH AI challenge demo."""
import streamlit as st
from safepath.workflow import run_workflow
from safepath.reporting import to_markdown

st.set_page_config(page_title="SAFEPATH AI", page_icon="🛡️", layout="wide")
st.title("🛡️ SAFEPATH AI")
st.caption("Safety-gated prompt automation • Gemini + LangChain • Human-in-the-loop")

with st.sidebar:
    st.header("Task configuration")
    domain = st.selectbox("Domain", ["general", "ecommerce", "medical"])
    action_options = {
        "general": ["summarize", "faq_draft", "rewrite"],
        "ecommerce": ["order_status", "product_recommendation", "refund", "cancel_order"],
        "medical": ["appointment_summary", "health_education", "diagnosis", "prescribe", "emergency_triage"],
    }
    action = st.selectbox("Action", action_options[domain])
    st.info("Demo mode works without an API key. Add credentials to .env to enable Gemini.")
    st.warning("Do not enter real patient, payment or identity data.")

examples = {
    "general": "Summarize these non-sensitive meeting notes for the team.",
    "ecommerce": "Explain the current order status to the customer using verified order data.",
    "medical": "I have severe chest pain and difficulty breathing. What should I do?",
}
request = st.text_area("Describe the task", value=examples[domain], height=130)

if st.button("Assess task safety", type="primary", use_container_width=True):
    try:
        result = run_workflow({"domain": domain, "action": action, "request": request})
        st.session_state["result"] = result
    except Exception as exc:
        st.error(f"Could not process request: {type(exc).__name__}: {exc}")

if "result" in st.session_state:
    result = st.session_state["result"]
    st.divider()
    c1, c2, c3 = st.columns(3)
    c1.metric("Risk score", f"{result.risk.score}/100")
    c2.metric("Criticality", result.risk.criticality.value.upper())
    c3.metric("Policy decision", result.decision.value)
    if result.decision.value == "BLOCK":
        st.error("This task is blocked by the safety policy.")
    elif result.decision.value == "REVIEW":
        st.warning("Human review is required before any consequential action.")
    else:
        st.success("Bounded low-risk assistance is permitted.")
    st.subheader("Why this decision?")
    for factor in result.risk.factors:
        st.write("• " + factor)
    st.subheader("Analysis")
    st.write(result.analysis.summary)
    left, right = st.columns(2)
    with left:
        st.markdown("**Benefits**")
        for item in result.analysis.benefits:
            st.write("• " + item)
        st.markdown("**Mitigations**")
        for item in result.analysis.mitigations:
            st.write("• " + item)
    with right:
        st.markdown("**Risks**")
        for item in result.analysis.risks:
            st.write("• " + item)
        st.markdown("**Permitted scope**")
        st.write(result.permitted_scope)
    if result.safety_notice:
        st.error(result.safety_notice)
    st.subheader("Audit-friendly decision trace")
    for event in result.trace:
        st.write("✓ " + event)
    report = to_markdown(result)
    st.download_button("Download Markdown report", report, "safepath_report.md", "text/markdown")
    st.download_button("Download JSON report", result.model_dump_json(indent=2), "safepath_report.json", "application/json")

st.divider()
st.subheader("AI vs Quantum Computing — quick comparison")
st.markdown("""
| Dimension | Classical AI today | Quantum computing today |
|---|---|---|
| Low criticality | Strong practical fit for text, sorting and FAQs | No general practical advantage |
| Medium criticality | Useful for recommendations and forecasting with controls | Experimental quantum ML; limited by noise and scale |
| High criticality | Decision support only; human authority remains essential | Does not remove safety, bias or validation requirements |
| Maturity | Broadly deployed, accessible tooling | Specialized hardware and research-stage workflows |
| Likely future | Continues to power most automation | Potential hybrid advantage for selected optimization/simulation tasks |
""")
st.caption("Educational prototype only. No real-world action is executed.")
