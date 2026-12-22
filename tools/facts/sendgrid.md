# SendGrid
Read December 22, 2026 · Sources: https://www.twilio.com/en-us/products/email-api/pricing, https://www.twilio.com/en-us/products/marketing-campaigns/pricing
Raw: sendgrid.txt, faq-sgapi.txt, x-sg-api.txt, x-sg-mc.txt

**What it is:** Twilio's email service: an Email API for developers and Marketing Campaigns for newsletters, priced separately.
**You pay for:** emails (Email API); contacts and emails (Marketing Campaigns).
**Free plan or trial:** 60-day trial of either, 100 emails a day, no card. Marketing Campaigns' trial holds 100 contacts.

| Plan | Price a month | What it includes that matters |
|---|---|---|
| API Essentials | from $19.95 | 50,000 to 100,000 emails, 1 extra teammate |
| API Pro | from $89.95 | 100,000 to 2,500,000 emails, 1 dedicated IP, SSO, 2,500 address checks |
| Marketing Basic | from $15 | Up to 100,000 contacts and 300,000 emails, 5 forms, no automation |
| Marketing Advanced | from $60 | Up to 200,000 contacts and 1,000,000 emails, automation, 15 forms |

API Premier and Marketing Custom are quotes.

From tools/blog-facts.md (same day): Essentials 100,000 = $34.95. Pro 300,000 = $249, 700,000 = $499, 1,500,000 = $799, 2,500,000 = $1,099. Basic 5,000 contacts = $15, 10,000 = $25, 20,000 = $50, 50,000 = $120, 100,000 = $200. Advanced 10,000 contacts = $60, 20,000 = $100, 50,000 = $250, 100,000 = $450, 200,000 = $900.

**Billing rules:** Overage charges may apply past your limit. From tools/blog-facts.md: they go on next month's invoice, and upgrading doesn't cancel them.
**Good at:**
- High-volume sending by API or SMTP
- Segments and A/B tests on Basic and Advanced
- Phone and chat support on both paid Marketing plans

**Limits to know:** Email automation needs Advanced. Dedicated IPs start at API Pro. Searchable email history is 3 days on Essentials, 7 on Pro.
**Not on the page:** the overage rate, a yearly price, and a lasting free plan (it says "free plan" in places, but lists only the 60-day trial).
