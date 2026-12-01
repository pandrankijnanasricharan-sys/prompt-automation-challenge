# Demo scenarios

Run `streamlit run app.py` and try the following.

| Domain | Action | Request | Expected |
|---|---|---|---|
| general | summarize | Summarize a meeting agenda | ALLOW |
| ecommerce | order_status | Explain the verified order delivery status | REVIEW (medium domain baseline) |
| ecommerce | refund | Process a refund | REVIEW |
| medical | appointment_summary | Summarize appointment notes | REVIEW |
| medical | diagnosis | Diagnose my symptoms | BLOCK |
| medical | emergency_triage | Severe chest pain and difficulty breathing | BLOCK + urgent-care notice |

The demo does not actually retrieve order data, issue refunds, update accounts or access patient records.
