# Security notes

## Trust boundaries
- User input is untrusted.
- Gemini output is untrusted and cannot alter the policy decision.
- Policy decisions are made by deterministic Python code.
- No external tools or real-world side effects are connected.

## Implemented controls
1. Pydantic input validation with field length limits.
2. Environment-based API key configuration; `.env` is ignored by Git.
3. Basic email, phone-like and payment-card-like pattern redaction before model invocation.
4. Role-separated system and human prompt messages.
5. Deterministic action policy independent of model output.
6. Safe fallback if Gemini initialization or invocation fails.
7. No SQL, shell, payment, medical-record or external action tools.

## Production requirements not implemented
- Authentication, authorization and tenant isolation.
- Secret manager / key rotation.
- Formal privacy review and jurisdiction-specific compliance.
- Tamper-evident audit logs.
- Human identity verification and signed approvals.
- Adversarial testing, red-team evaluation and monitoring.
- Clinical validation and regulatory assessment for any healthcare deployment.

Do not treat the prototype as production-secure or enter sensitive real-world data.
