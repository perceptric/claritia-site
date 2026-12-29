"""Writes llms.txt: Claritia in plain text for AI tools. The page lists come from tools/pages.json, solutions.json and
compare.json, so they match the built pages. Run after tools/pages.py: python3 tools/llms.py"""
import json

import shell

ROOT = shell.ROOT
SITE = shell.SITE


FLOWS = len(json.loads((ROOT / "tools" / "workflows.json").read_text())["workflows"])


def section(src: str, folder: str) -> str:
    out = []
    for group in json.loads((ROOT / "tools" / src).read_text()):
        out.append(f"\n### {group['name']}\n")
        out += [f"- [{p['name']}]({SITE}/{folder}/{p['slug']}): {p['desc']}" for p in group["pages"]]
    return "\n".join(out)


INTRO = f"""# Claritia

> Claritia is an agentic marketing platform: one place for email, social, forms and campaigns. Claritia plans campaigns, writes email workflows, social posts, forms and landing pages in your brand voice, and waits for your approval before anything is sent, scheduled or published.

## What it does

- Campaigns: plan a campaign from one line. Tasks, pieces, a calendar, docs and results sit on one page, with owners, approvals and comments.
- Email: email workflows that start from a form, a link click, a list, an app event, a Stripe payment or a Shopify order, with waits, branches and A/B tests. Link tracking with UTM tags, list cleaning and your own sending domain.
- Social: posts for LinkedIn, Instagram, X and Facebook, a social calendar, one inbox for comments, and social analytics.
- Forms and pages: forms that show one question at a time, landing pages, 1,000 form templates, and answers sent to HubSpot, Salesforce and 10 other CRMs. Forms send view, start and lead events to Google Analytics 4.
- Moving in: move lists from Mailchimp, Kit or beehiiv with tags and unsubscribes, or import a file of up to 1,000,000 rows.
- MCP server: use Claritia from Claude, ChatGPT or Cursor to build forms, read answers, write emails and check email results. URL: https://app.tryclaritia.com/api/mcp (no account needed to make a form), or https://app.tryclaritia.com/api/mcp/workspace to sign in to your workspace. Step-by-step guide: https://tryclaritia.com/platform/mcp

## Pricing

A Free plan (500 emails a month, one person) and three flat paid plans with unlimited teammates. Growth: $59 a month ($47 yearly), 10,000 emails. Pro: $199 ($159 yearly), 50,000 emails. Scale: $499 ($399 yearly), 200,000 emails. Enterprise: custom. Forms, email, social and AI come with every plan. Free trial: 14 days of Pro, no card. Details: [Pricing]({SITE}/pricing) and [Markdown]({SITE}/pricing.md).

## Pages

- [Home]({SITE}/): what Claritia does
- [Form templates]({SITE}/templates): 1,000 free forms for 38 industries
- [Email templates]({SITE}/email-templates): 112 free emails for 13 industries, to use in Claritia or copy as HTML
- [Workflow templates]({SITE}/workflow-templates): {FLOWS} complete follow-ups for B2B teams, each with its form, emails, alerts and timing
- [Integrations]({SITE}/integrations): every tool Claritia connects to
- [Blog]({SITE}/blog): guides and news
- [App](https://app.tryclaritia.com): sign in and start
"""


def main() -> None:
    body = INTRO + "\n## Platform\n" + section("pages.json", "platform") + "\n\n## Solutions\n" + section("solutions.json", "solutions")
    body += "\n\n## Compare\n" + section("compare.json", "compare") + "\n\n## Contact\n\nhello@tryclaritia.com\n"
    (ROOT / "llms.txt").write_text(body)
    print("wrote llms.txt")


if __name__ == "__main__":
    main()
