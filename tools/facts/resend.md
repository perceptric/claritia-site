# Resend
Read December 22, 2026 · Sources: https://resend.com/pricing, https://resend.com/docs/knowledge-base/account-quotas-and-limits, https://resend.com/docs/mcp-server
Raw: resend.txt, resend.home.txt, faq-resend.txt, x-resend-limits.txt, h-resend-mcp.txt

**What it is:** An email service for developers, for transactional and marketing email.
**You pay for:** emails (transactional) and contacts (marketing), as two separate plans.
**Free plan or trial:** Free plan: 3,000 transactional emails a month, 100 a day, plus unlimited marketing emails to 1,000 contacts. No trial.

| Transactional plan | Price a month (monthly billing only) | What it includes that matters |
|---|---|---|
| Free | $0 | 3 domains, 10,000 automation runs |
| Pro | $20 for 50,000 emails | 10 domains, no daily limit |
| Scale | $90 for 100,000 emails | 1,000 domains, Slack channel |
| Enterprise | Custom | 99.99% uptime promise, SSO |

From tools/blog-facts.md (same day): Pro 100,000 = $35. Scale 200,000 = $160, 500,000 = $350, 1,000,000 = $650, 1,500,000 = $825, 2,500,000 = $1,150. Marketing Pro: 5,000 contacts = $40, 10,000 = $80, 15,000 = $120, 25,000 = $180, 50,000 = $250, 100,000 = $450, 150,000 = $650.

**Billing rules:** Each To, CC and BCC address is one email; received emails count too. Sending stops at the limit unless an admin turns on pay-as-you-go ($0.90 per 1,000 extra on these Pro and Scale plans). Extra automation runs cost $0.0015. Add-ons: 100 domains $20, dedicated IP $30 (Scale, over 3,000 emails a day), SSO $150 (Scale). Nonprofits can apply for 50% off.
**Good at:**
- API, SMTP and official code libraries
- Unlimited marketing sends to your contacts
- Open and click tracking on every plan
- 3 inboxes on every plan
- An MCP server for AI tools

**Limits to know:** Email data is kept 30 days. 10 requests a second per team. Keep bounces under 4% and spam reports under 0.08%.
**Not on the page:** yearly prices (there are none), SMS, sign-up forms.
