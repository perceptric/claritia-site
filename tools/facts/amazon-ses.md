# Amazon SES
Read December 22, 2026 · Sources: https://aws.amazon.com/ses/pricing/, https://aws.amazon.com/ses/
Raw: amazon-ses.txt, amazon-ses.home.txt

**What it is:** Amazon's pay-as-you-go service for sending and receiving email from your own app.
**You pay for:** emails, counted per recipient, plus attachment data.
**Free plan or trial:** No lasting free plan shown. New AWS customers get up to $200 in credits, to use within 12 months.

| Plan | Price per 1,000 emails, first 10M a month | What it includes that matters |
|---|---|---|
| À la carte | $0.10 | Sending only; features are billed one by one |
| Essentials | $0.16 | Deliverability insights |
| Pro | $0.22, plus $105 a month | Managed dedicated IPs, address checks, inbox placement tests |
| Enterprise | $0.23, plus $500 a month | Sending across two regions, separate tenants |

Pro and Enterprise fees are per account, per region.

**Billing rules:** New accounts start on Essentials and can switch to à la carte at any time. Attachment data costs $0.12 per GB (Amazon's examples apply it to the whole message). On the three plans, rates drop past 10M emails. Amazon's example: 250,000 emails of 32KB on Essentials cost $40.96 a month. Other AWS services you use are billed separately.
**Good at:**
- Very low cost per email: 50,000 on Essentials is $8 before data (worked out)
- No contract or upfront commitment
- Transactional and marketing email by API or SMTP
- Dedicated IPs: $24.95 a month each, or managed from $15 a month plus a per-email fee

**Limits to know:** It's built for developers. On Essentials, dedicated IPs and address checks ($0.01 each) are add-ons.
**Not on the page:** a campaign editor, sign-up forms or contact lists, sending limits for new accounts, and support costs.

**Added December 26, 2026** (from search results quoting the company's own pages, so open the page before leaning on it): SES can keep a contact list and host an unsubscribe page once a developer sets it up.
