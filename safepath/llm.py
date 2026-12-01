"""Gemini LCEL chain with deterministic offline demo fallback."""
import logging
from langchain_core.output_parsers import StrOutputParser
from safepath.config import get_settings
from safepath.prompts import ANALYSIS_PROMPT
from safepath.schemas import ModelAnalysis

logger = logging.getLogger(__name__)

def _demo_analysis(domain: str, action: str, decision: str) -> ModelAnalysis:
    return ModelAnalysis(
        summary=f"Demo analysis for the {domain} task '{action}'. No external action was performed.",
        benefits=[
            "Reduces repetitive manual work.",
            "Improves response consistency.",
            "Makes routine information easier to access."
        ],
        risks=[
            "Incorrect or incomplete input may produce an unsuitable result.",
            "Model output may be inaccurate or omit important context.",
            "Sensitive data or unauthorized actions could create harm."
        ],
        mitigations=[
            "Validate inputs and use authoritative source data.",
            "Apply least-privilege access and redact sensitive information.",
            "Require human review for consequential actions."
        ],
        human_oversight="Follow the policy decision. A model response is not authorization."
    )

def generate_analysis(task, risk, decision, scope) -> tuple[ModelAnalysis, str]:
    """Generate validated model analysis; fall back safely when configured."""
    settings = get_settings()
    if settings["demo_mode"] or not settings["google_api_key"]:
        return _demo_analysis(task.domain, task.action, decision.value), "DEMO"
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        llm = ChatGoogleGenerativeAI(
            model=settings["gemini_model"],
            google_api_key=settings["google_api_key"],
            temperature=0.2,
            timeout=30,
            max_retries=2,
        )
        # LCEL: PromptTemplate -> Gemini -> string parser.
        chain = ANALYSIS_PROMPT | llm | StrOutputParser()
        raw = chain.invoke({
            "domain": task.domain,
            "action": task.action,
            "criticality": risk.criticality.value,
            "decision": decision.value,
            "scope": scope,
            "request": task.request[:3000],
        })
        # A strict second pass is deliberately avoided: parse a stable plain-text
        # answer into bounded fields without trusting it to change policy.
        lines = [line.strip(" -*\t") for line in raw.splitlines() if line.strip()]
        summary = raw[:1200].strip() or "Gemini returned an empty response."
        bullets = [line[:300] for line in lines if len(line) > 12]
        bullets = (bullets + ["Validate output against authoritative information."])[:5]
        return ModelAnalysis(
            summary=summary,
            benefits=bullets[:3] or ["May reduce repetitive work."],
            risks=["Generated content may be inaccurate.", "Context may be incomplete."],
            mitigations=["Verify important facts independently.", "Keep human approval for consequential actions."],
            human_oversight="Follow the deterministic policy decision; Gemini cannot authorize execution."
        ), settings["gemini_model"]
    except Exception as exc:  # provider errors must not crash the application
        logger.exception("Gemini analysis failed; using safe fallback.")
        return _demo_analysis(task.domain, task.action, decision.value), f"DEMO_FALLBACK ({type(exc).__name__})"
