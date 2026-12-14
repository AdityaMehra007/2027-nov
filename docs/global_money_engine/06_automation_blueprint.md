# Deliverable 6: 24 Business-Ops Workflows, n8n Designs & Human Controls

Human-in-the-Loop (`SecurityGovernor`) enforcement: outbound client messages, commercial proposals, invoices, payment reminders, upsell offers, and statutory tax filings pause in `PendingActionsQueue` until human sign-off.

| ID | Workflow | Category | Trigger | Cron | Integrations | Setup / Maint (INR) | Error Handling | Human Gate |
|---|---|---|---|---|---|---:|---|---|
| `GM-WF-01` | Market Research | INTELLIGENCE | `CRON` | `0 6 * * 1` | Web Search, SQLite | ₹500 / ₹200 | Exponential backoff + source freshness tag | `False` |
| `GM-WF-02` | Competitor Monitoring | INTELLIGENCE | `CRON` | `0 7 * * *` | HTTP Diff, Slack | ₹500 / ₹200 | Graceful 429 retry + diff threshold filter | `False` |
| `GM-WF-03` | Lead Discovery | PIPELINE | `CRON` | `0 8 * * 1-5` | Google Places, SQLite | ₹1,000 / ₹400 | Rate-limit jitter + schema validation | `False` |
| `GM-WF-04` | Lead Qualification | PIPELINE | `EVENT` | `*/30 * * * *` | LLM Router, CRM DB | ₹500 / ₹300 | Fallback to deterministic rule scorer on API timeout | `False` |
| `GM-WF-05` | CRM Entry | PIPELINE | `EVENT` | `*/15 * * * *` | CRM DB, Webhook | ₹500 / ₹150 | Idempotent upsert key + dead-letter queue on lock | `False` |
| `GM-WF-06` | Customer Outreach | GROWTH | `WEBHOOK` | `0 10 * * 1-5` | WhatsApp API, SMTP | ₹1,500 / ₹500 | DND/opt-out check + rate cap + DLQ | `True` |
| `GM-WF-07` | Appointment Scheduling | GROWTH | `EVENT` | `*/10 * * * *` | Cal.com, Google Calendar | ₹500 / ₹200 | Conflict double-check + timezone normalization | `False` |
| `GM-WF-08` | Proposal Generation | SALES | `EVENT` | `0 */4 * * *` | Jinja2/PDF, CRM DB | ₹1,000 / ₹250 | Schema validation + non-negative pricing guard | `True` |
| `GM-WF-09` | Invoice Generation | FINANCE | `EVENT` | `0 18 * * *` | Razorpay, SQLite | ₹1,000 / ₹300 | Idempotency key + GST/LUT rule check | `True` |
| `GM-WF-10` | Payment Reminders | FINANCE | `CRON` | `0 11 * * 1-5` | Razorpay, Email/WA | ₹500 / ₹200 | Skip if already settled + max 3 polite nudges | `True` |
| `GM-WF-11` | Customer Onboarding | DELIVERY | `EVENT` | `*/15 * * * *` | Webhook, Portal DB | ₹1,000 / ₹300 | HMAC signature verify + retry 3x on provisioning failure | `False` |
| `GM-WF-12` | Product / Service Delivery | DELIVERY | `EVENT` | `0 */2 * * *` | FastAPI, GitHub/Docker | ₹2,000 / ₹500 | Automated pytest smoke + staging fallback | `False` |
| `GM-WF-13` | Customer Support | DELIVERY | `EVENT` | `*/5 * * * *` | Helpdesk, RAG KB | ₹1,000 / ₹400 | Abstain to human queue when confidence < 0.75 | `False` |
| `GM-WF-14` | Feedback Collection | RETENTION | `CRON` | `0 16 * * 5` | Forms, CRM DB | ₹300 / ₹100 | 14-day cooldown window per customer | `False` |
| `GM-WF-15` | Renewals | RETENTION | `CRON` | `0 9 * * *` | Stripe/Razorpay, CRM DB | ₹500 / ₹200 | Alert 14 days pre-expiry + smart card retry | `False` |
| `GM-WF-16` | Upselling | GROWTH | `CRON` | `0 14 * * 2,5` | Usage DB, CRM DB | ₹500 / ₹200 | Trigger only when account utilization > 80% & NPS >= 8 | `True` |
| `GM-WF-17` | Bookkeeping | FINANCE | `CRON` | `0 21 * * *` | Bank CSV, SQLite | ₹1,000 / ₹300 | Double-entry balance invariant check + alert on mismatch | `False` |
| `GM-WF-18` | Expense Tracking | FINANCE | `CRON` | `0 20 * * *` | Cloud Billing, SQLite | ₹500 / ₹150 | Budget anomaly alert if token/API cost > 20% of revenue | `False` |
| `GM-WF-19` | Profit Calculations | FINANCE | `CRON` | `0 22 * * *` | SQLite, Tax Engine | ₹500 / ₹150 | Strict revenue vs net profit separation check | `False` |
| `GM-WF-20` | Daily Performance Reporting | EXECUTIVE | `CRON` | `0 6 * * *` | Antigravity, Markdown | ₹500 / ₹100 | Guaranteed delivery fallback to local disk report | `False` |
| `GM-WF-21` | Tax-Document Organization | COMPLIANCE | `CRON` | `0 19 * * 0` | Drive/S3, Ledger DB | ₹500 / ₹200 | Missing invoice flag + CA export zip | `True` |
| `GM-WF-22` | Business Intelligence | EXECUTIVE | `CRON` | `0 8 * * 0` | SQLite, Analytics | ₹1,000 / ₹300 | Sample-size validity check before cohort conclusions | `False` |
| `GM-WF-23` | Opportunity Discovery | INTELLIGENCE | `CRON` | `0 9 * * 1` | Ranker, Market DB | ₹500 / ₹150 | Dynamic weighted scoring + rejected-idea filter | `False` |
| `GM-WF-24` | Workflow Monitoring | OPS | `CRON` | `*/10 * * * *` | DLQ, Health Check | ₹500 / ₹200 | 3x retry -> dead-letter capture -> self-heal alert | `False` |
