"""
Research engine: breaks the daily scan into 3 focused search blocks that run
sequentially, avoiding rate-limit errors caused by one massive API call.

Each block uses claude-sonnet-4-6 with a short, targeted prompt.
A 15-second pause between blocks keeps token-per-minute usage well within
Anthropic's standard rate limits.

Threat-vector framing (reflected in search blocks):
  1. Payments competitors — Stripe, Adyen, PayPal M&A, Square/Block, Klarna, BNPL
  2. Agentic commerce signals — AI agents (ChatGPT, Gemini, Perplexity) gaining checkout
     capability; any protocol or standard enabling AI-native transactions
  3. Commerce platform competitors + VC signals (BigCommerce, TikTok Shop, Buy with Prime,
     social commerce, headless commerce funding)
"""

import logging
import time
from datetime import datetime, timedelta

import anthropic

import config
from data.competitors import (
    AGENTIC_COMMERCE_SIGNALS,
    PAYMENTS_COMPETITOR_NAMES,
    PLATFORM_COMPETITOR_NAMES,
)

logger = logging.getLogger(__name__)

# ── Compact system prompt ─────────────────────────────────────────────────────

_SEARCH_SYSTEM = """\
You are a competitive intelligence analyst for Shopify (SHOP), \
the leading multi-channel commerce platform (~10% of U.S. e-commerce, \
Shopify Payments as highest-margin revenue driver).

HIGHEST PRIORITY THREAT — Agentic commerce: AI agents (ChatGPT, Gemini, Perplexity, Claude) \
gaining native checkout capability would bypass Shopify's storefront and payments layer entirely, \
disintermediating Shopify from the merchant-consumer transaction.

PAYMENTS THREATS: Stripe (most direct competitor to Shopify Payments; watch for Stripe/PayPal M&A), \
Adyen (expanding into SMB/mid-market), PayPal (consumer checkout button; M&A target), \
Square/Block, Klarna, Affirm, Apple Pay, Google Pay.

PLATFORM THREATS: BigCommerce, WooCommerce, Adobe Commerce/Magento, Salesforce Commerce Cloud, \
TikTok Shop, Amazon Buy with Prime, Instagram/Facebook Shops, Bolt checkout.

For each finding, output one line in this EXACT format (pipe-delimited):
FINDING|||[Company]|||[investment|product|acquisition|partnership|platform_shift|agentic_commerce|vc_signal]|||[HIGH|MEDIUM]|||[VC firm or N/A]|||[One sentence with key detail: $amount, product name, merchant name, capability launched, etc.]|||[Source URL]

HIGH relevance: AI agent gains checkout/buying capability; Stripe or Adyen M&A or major product launch; \
PayPal acquisition talks; Amazon Buy with Prime expansion; TikTok Shop major GMV milestone or U.S. expansion; \
major merchant leaves Shopify; new agentic commerce protocol gains adoption.
MEDIUM relevance: BNPL company launches competing shopping app or discovery feature; BigCommerce/WooCommerce \
raises funding or wins enterprise merchant; headless commerce startup raises Series B+; social commerce \
reports strong growth; browser or OS adds native checkout feature.
Do NOT output LOW relevance findings.
When done searching, output: BLOCK_COMPLETE
"""

# ── Three focused search blocks ───────────────────────────────────────────────

def _date_range() -> str:
    today    = datetime.now()
    week_ago = today - timedelta(days=7)
    return f"{week_ago.strftime('%B %d')}–{today.strftime('%B %d, %Y')}"


_SEARCH_BLOCKS = [
    {
        "name": "payments_competitors",
        "prompt_template": """\
Search for news from the past 7 days ({date_range}) about payments companies \
that compete with or could reshape Shopify Payments:

• Stripe — any product launches, funding, M&A activity, merchant platform expansion, AI features.
  ESPECIALLY: any news about Stripe acquiring or merging with PayPal, or Stripe buying \
  any major payments company. Search: "Stripe PayPal" AND "acquisition" OR "merger" 2025 2026
• Adyen — SMB expansion ("Adyen for Platforms"), new merchant wins in Shopify's segment, \
  unified commerce push, earnings, product announcements
• PayPal — acquisition rumors (being acquired by Stripe, Apple, or any tech company), \
  new checkout features, Venmo commerce, PayPal One Touch expansion
• Block / Square — Square Online updates, Cash App Pay checkout expansion, merchant platform news
• Klarna — IPO news, shopping app expansion, new merchant partnerships, BNPL market share
• Affirm — Shopify partnership updates, new merchant integrations, product expansion
• Apple Pay / Google Pay — new checkout features, merchant adoption milestones, Tap to Pay
• Checkout.com, Worldpay, Fiserv — any move into SMB/mid-market competing with Shopify Payments

Search: "Stripe" news {month_year}, "Adyen" announcement {month_year}, \
"PayPal acquisition" 2025 2026, "Klarna IPO" OR "Klarna expansion" {month_year}.
Output all HIGH and MEDIUM relevance FINDING||| lines, then: BLOCK_COMPLETE""",
    },
    {
        "name": "agentic_commerce",
        "prompt_template": """\
Search for news from the past 7 days ({date_range}) about AI agents gaining the ability \
to shop, browse products, and complete purchases — the most strategically important \
threat category for Shopify:

PART A — AI agent checkout capabilities (search each):
• "ChatGPT" shopping OR checkout OR "buy" OR commerce OR "add to cart" {month_year}
• "ChatGPT" agent OR "GPT-4o" purchasing OR transactions OR payments 2025 2026
• "Gemini" shopping OR checkout OR commerce OR "buy" Google 2025 2026
• "Perplexity" shopping OR "buy with Pro" OR checkout OR commerce {month_year}
• "Claude" OR "Anthropic" shopping OR commerce OR "computer use" purchasing 2025 2026
• "Meta AI" OR "Llama" shopping OR WhatsApp commerce OR Instagram checkout agent 2025 2026
• "Copilot" Microsoft shopping OR checkout OR browser commerce 2025 2026
• "Siri" OR "Apple Intelligence" shopping OR checkout OR purchasing 2025 2026

PART B — Agentic commerce infrastructure and protocols:
• "MCP" OR "Model Context Protocol" commerce OR payments OR shopping OR checkout 2025 2026
• "AI agent" payments OR checkout OR "autonomous shopping" OR "agentic commerce" 2025 2026
• OpenAI OR Google OR Anthropic "commerce API" OR "shopping API" OR "payments API" 2025 2026
• "browser agent" OR "computer use" shopping OR checkout automation 2025 2026
• Shopify "AI agent" OR "MCP server" OR "agentic" OR "headless checkout" 2025 2026

PART C — Amazon AI commerce:
• Amazon Rufus shopping agent new features OR expansion {month_year}
• Amazon "agentic" OR "AI shopping" new capability 2025 2026

Output all HIGH and MEDIUM relevance FINDING||| lines, then: BLOCK_COMPLETE""",
    },
    {
        "name": "platform_competitors_and_vc",
        "prompt_template": """\
Search for news from the past 7 days ({date_range}) about:

PART A — Commerce platform competitors:
• TikTok Shop — U.S. GMV milestones, new merchant tools, TikTok Shop vs Shopify merchant adoption
• Amazon "Buy with Prime" — new merchant adoption, feature expansion, Shopify relationship
• BigCommerce (BIGC) — earnings, new features, enterprise merchant wins
• WooCommerce — major updates, market share data, new integrations
• Instagram / Facebook Shops — new commerce features, checkout updates, merchant tools
• Bolt — one-click checkout news, funding, Shopify merchant adoption
• Wix OR Squarespace — e-commerce feature launches competing with Shopify's SMB base

PART B — Social and next-gen commerce:
• "social commerce" GMV OR growth OR market share 2025 2026
• "headless commerce" OR "composable commerce" funding OR adoption 2025 2026
• "live commerce" OR "livestream shopping" U.S. expansion 2025 2026

PART C — VC signals in commerce and payments:
• "Sequoia" OR "a16z" OR "Andreessen Horowitz" commerce OR payments investment {month_year}
• "Bessemer" OR "Index Ventures" OR "QED" e-commerce OR fintech investment {month_year}
• "Ribbit Capital" OR "General Catalyst" payments OR commerce {month_year}
• new commerce OR checkout startup raised funding Series B C 2026

Output all HIGH and MEDIUM relevance FINDING||| lines, then: BLOCK_COMPLETE""",
    },
]


# ── Parsing ───────────────────────────────────────────────────────────────────

def _parse_findings(text: str) -> list[dict]:
    findings = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("FINDING|||"):
            continue
        parts = line.split("|||")
        if len(parts) < 7:
            logger.warning("Skipping malformed finding: %s", line[:100])
            continue
        findings.append({
            "company":     parts[1].strip(),
            "type":        parts[2].strip().lower(),
            "relevance":   parts[3].strip().upper(),
            "vc_firm":     parts[4].strip(),
            "description": parts[5].strip(),
            "source":      parts[6].strip(),
            "found_at":    datetime.now().isoformat(),
        })
    return findings


# ── Single block runner ───────────────────────────────────────────────────────

def _run_block(client: anthropic.Anthropic, block: dict) -> list[dict]:
    """Run one focused search block. Returns findings (empty list on failure)."""
    date_range  = _date_range()
    month_year  = datetime.now().strftime("%B %Y")
    user_prompt = block["prompt_template"].format(
        date_range=date_range,
        month_year=month_year,
    )

    messages       = [{"role": "user", "content": user_prompt}]
    accumulated    = ""
    continuations  = 0
    max_cont       = 3

    while continuations <= max_cont:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=3000,
            system=_SEARCH_SYSTEM,
            tools=[{"type": "web_search_20260209", "name": "web_search"}],
            messages=messages,
        )

        for content_block in response.content:
            if hasattr(content_block, "text"):
                accumulated += content_block.text + "\n"

        if response.stop_reason == "end_turn":
            break
        elif response.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": response.content})
            continuations += 1
            logger.debug("Block '%s' pause_turn %d/%d", block["name"], continuations, max_cont)
        else:
            logger.warning("Block '%s' unexpected stop_reason=%s", block["name"], response.stop_reason)
            break

    return _parse_findings(accumulated)


# ── Main entry point ──────────────────────────────────────────────────────────

BLOCK_PAUSE_SECONDS = 15


def run_research() -> list[dict]:
    """
    Run daily research across 3 sequential focused search blocks.
    """
    client = anthropic.Anthropic(
        api_key=config.ANTHROPIC_API_KEY,
        timeout=180.0,
    )

    all_findings: list[dict] = []

    for i, block in enumerate(_SEARCH_BLOCKS):
        logger.info(
            "Search block %d/%d — %s", i + 1, len(_SEARCH_BLOCKS), block["name"]
        )
        try:
            findings = _run_block(client, block)
            all_findings.extend(findings)
            logger.info("  → %d finding(s)", len(findings))
        except anthropic.RateLimitError:
            logger.warning(
                "Block '%s' hit rate limit — waiting 60 s then skipping.",
                block["name"],
            )
            time.sleep(60)
        except Exception as exc:
            logger.error(
                "Block '%s' failed (%s) — continuing with remaining blocks.",
                block["name"], exc,
            )

        if i < len(_SEARCH_BLOCKS) - 1:
            logger.debug("Pausing %d s before next block …", BLOCK_PAUSE_SECONDS)
            time.sleep(BLOCK_PAUSE_SECONDS)

    seen:    set[str]  = set()
    deduped: list[dict] = []
    for f in all_findings:
        key = f"{f['company'].lower()}|{f['type'].lower()}"
        if key not in seen:
            seen.add(key)
            deduped.append(f)

    deduped.sort(key=lambda f: (0 if f.get("relevance") == "HIGH" else 1))

    logger.info(
        "Research complete — %d unique findings (%d HIGH, %d MEDIUM) across %d blocks",
        len(deduped),
        sum(1 for f in deduped if f.get("relevance") == "HIGH"),
        sum(1 for f in deduped if f.get("relevance") == "MEDIUM"),
        len(_SEARCH_BLOCKS),
    )
    return deduped
