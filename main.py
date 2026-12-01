"""Command-line interface for SAFEPATH AI."""
import argparse
from safepath.workflow import run_workflow
from safepath.reporting import save_json, to_markdown

def main() -> None:
    parser = argparse.ArgumentParser(description="SAFEPATH AI policy-gated automation demo")
    parser.add_argument("--domain", required=True, help="general, ecommerce, or medical")
    parser.add_argument("--action", required=True, help="e.g. summarize, order_status, refund, diagnosis")
    parser.add_argument("--request", required=True, help="Task description (do not include sensitive data)")
    args = parser.parse_args()
    result = run_workflow(vars(args))
    print(to_markdown(result))
    print(f"\nJSON report saved to: {save_json(result)}")

if __name__ == "__main__":
    main()
