---
title: Snel Billing Assistant
sdk: docker
app_port: 7860
---

# Snel Billing AI Assistant

Read-only Freshdesk billing dashboard. No ticket updates, rules, or customer replies.

## Vercel
Use the repository root and FastAPI preset with default commands. The root serves sample data. For live access set production-only FRESHDESK_API_KEY and BILLING_PASSWORD (unique random ASCII password, minimum 16 characters), then redeploy. Open /live over HTTPS with username billing. Keep deployment protection enabled for team use. Optional FRESHDESK_BILLING_GROUP_ID overrides group discovery. Optional OPENAI_API_KEY enables approved draft requests. No GPU runtime is included. Test with python -m unittest after installing requirements.txt.

## Streamlit setup
Use Python 3.11+, `pip install -r requirements-streamlit.txt`, then `streamlit run streamlit_ui.py`. Set environment variables `FRESHDESK_API_KEY` and optionally `OPENAI_API_KEY` (AI analysis is opt-in per ticket). Default Freshdesk domain: snel.freshdesk.com. Use an authorized least-privilege account. Never commit credentials or customer data. Run locally or on a private authenticated deployment; do not expose this dashboard publicly.

The dashboard lists Billing group tickets updated within the last 30 days, subject to Freshdesk pagination limits. Urgency and overdue indicators use existing Freshdesk fields. AI drafts are suggestions only. External AI processing requires organizational approval. No scheduled monitoring is enabled. Demo mode uses synthetic data.

## Hugging Face Spaces
Create a private Docker Space using CPU Basic. Upload this repository's files to the Space (do not upload secrets). Confirm private access before setting FRESHDESK_API_KEY in Settings > Variables and secrets. For public demos, leave all API keys unset. Optional OPENAI_API_KEY enables subject-only AI triage after approval. Free instances may sleep. This deployment is not a continuous monitoring service.
