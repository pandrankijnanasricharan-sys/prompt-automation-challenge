"""Export workflow results to JSON and Markdown."""
import json
from pathlib import Path
from safepath.schemas import WorkflowResult

def to_markdown(result: WorkflowResult) -> str:
    return f"""# SAFEPATH AI Decision Report

- **Domain:** {result.domain}
- **Action:** {result.action}
- **Criticality:** {result.risk.criticality.value.upper()}
- **Risk score:** {result.risk.score}/100
- **Decision:** {result.decision.value}
- **Analysis mode:** {result.model_used}

## Risk factors
""" + "\n".join(f"- {item}" for item in result.risk.factors) + f"""

## Permitted scope
{result.permitted_scope}

## Analysis
{result.analysis.summary}

### Benefits
""" + "\n".join(f"- {item}" for item in result.analysis.benefits) + """

### Risks
""" + "\n".join(f"- {item}" for item in result.analysis.risks) + """

### Mitigations
""" + "\n".join(f"- {item}" for item in result.analysis.mitigations) + f"""

## Human oversight
{result.analysis.human_oversight}

## Safety notice
{result.safety_notice or "No domain-specific safety notice."}

## Decision trace
""" + "\n".join(f"- {item}" for item in result.trace)

def save_json(result: WorkflowResult, directory: str = "reports") -> Path:
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    target = path / "latest_report.json"
    target.write_text(result.model_dump_json(indent=2), encoding="utf-8")
    return target
