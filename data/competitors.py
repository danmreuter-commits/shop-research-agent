"""Shopify (SHOP) competitive landscape and strategic threat knowledge base.

Organized by threat vector. The agentic commerce category is the highest-priority
watch — if AI agents handle checkout natively, Shopify's core value proposition
(owning the merchant-consumer transaction layer) faces structural disruption.
"""

SHOPIFY_CONTEXT = """
ABOUT SHOPIFY (SHOP):
Shopify is the leading multi-channel commerce platform for merchants globally.

CORE PRODUCTS & REVENUE STREAMS:
- Merchant Solutions: Shopify Payments (largest revenue), Shopify Capital, Shopify Shipping,
  Shopify Markets (cross-border), Shopify Balance, Shopify Tax
- Subscription Solutions: Monthly/annual platform plans (Basic → Enterprise/Plus)
- Shopify Plus: Enterprise tier for high-volume merchants
- Shop App: Consumer-facing shopping app; Shopify's owned consumer touchpoint
- Shopify Audiences: Ad targeting product using Shopify's first-party data
- Point of Sale (POS): In-person retail payments hardware and software
- Shopify Fulfillment Network: Logistics and fulfillment services

BUSINESS MODEL: Take-rate on GMV (payments attach rate is key metric); subscription revenue;
  Merchant Solutions growing faster than subscriptions
MARKET POSITION: ~10% of U.S. e-commerce; largest SMB + mid-market commerce platform globally
KEY METRIC: GMV (Gross Merchandise Volume) and payments attach rate drive revenue growth

---

## THREAT VECTOR 1: AGENTIC COMMERCE (HIGHEST PRIORITY — existential strategic risk)

The core risk: if AI agents (ChatGPT, Gemini, Perplexity, Claude) handle product discovery
and checkout natively inside the AI interface, Shopify's storefront and checkout become
bypassed. Shopify becomes a backend fulfillment layer — commoditized.

The sequence to watch:
1. AI agent gains ability to browse, select, and purchase on behalf of user
2. Agent bypasses merchant storefront entirely (no Shopify checkout page rendered)
3. Shopify's Payments attach rate drops; consumer relationship owned by AI platform
4. Shopify's "Shop" app and merchant-consumer relationship disintermediated

Key companies and signals to monitor:
- OpenAI / ChatGPT: "Buy" functionality, shopping integrations, plugin/tool commerce APIs,
  ChatGPT agent making purchases, OpenAI commerce partnerships
- Google / Gemini: Google Shopping AI integration, Gemini agentic checkout, Google Pay +
  Gemini combined, Google's AI Overviews with buy buttons
- Perplexity AI: "Buy with Pro" feature, merchant API, checkout integration, commerce expansion
- Anthropic / Claude: Computer use for shopping, commerce tool use, agent purchasing
- Meta AI: Instagram/WhatsApp shopping via AI assistant, social commerce agent features
- Apple Intelligence: Siri commerce capabilities, in-app purchase via AI assistant
- Amazon Rufus / Amazon AI: AI shopping agent competing with open web commerce
- Microsoft Copilot: Shopping agent features, browser checkout automation
- MCP (Model Context Protocol) commerce tools: Any protocol/standard enabling AI agents
  to transact — watch for Shopify MCP server, payment MCP integrations

---

## THREAT VECTOR 2: PAYMENTS COMPETITORS (high priority)

Shopify Payments is Shopify's highest-margin product. Competitive pressure here directly
impacts take-rate and revenue quality.

DIRECT PAYMENTS THREATS:
- Stripe: Most direct competitor to Shopify Payments; also powers merchant checkout via
  Stripe Checkout / Payment Links. KEY WATCH: Stripe M&A activity (especially any PayPal
  acquisition talks or deal), Stripe's own merchant platform expansion, Stripe's AI features
- Adyen: Enterprise payments platform; direct competition for Shopify Plus / large merchant
  accounts; Adyen expanding into SMB via "Adyen for Platforms"; unified commerce push
- PayPal / Braintree / Venmo: Consumer payment button competing with Shop Pay; PayPal
  One Touch on merchant checkouts; KEY WATCH: PayPal acquisition by Stripe or any large tech
  company would reshape the payments landscape significantly
- Block / Square: POS and SMB payments; Square Online competes with Shopify; Cash App Pay
  as checkout alternative
- Klarna: Buy-now-pay-later embedded at checkout; Klarna's own shopping app and discovery
  features compete with Shop App; Klarna IPO / expansion moves
- Affirm: BNPL at checkout; Shopify partnership but also competes with Shopify's own BNPL
- Apple Pay / Google Pay: Accelerated checkout bypassing Shop Pay; growing default status
- Checkout.com: Enterprise payments expansion
- Worldpay / FIS / Fiserv: Traditional acquirers modernizing

---

## THREAT VECTOR 3: COMMERCE PLATFORM COMPETITORS

Full-platform alternatives merchants might choose instead of Shopify:

- BigCommerce (BIGC): Most direct enterprise challenger; headless commerce push
- WooCommerce / WordPress: Open-source; largest install base; "own your stack" appeal
- Adobe Commerce (Magento): Enterprise; owned by Adobe; strong B2B commerce
- Salesforce Commerce Cloud: Enterprise; deep CRM integration; B2C + B2B
- SAP Commerce Cloud: Large enterprise ERP-integrated commerce
- Wix / Squarespace: SMB website + commerce; compete for Shopify's small merchant base
- Amazon Seller Central / Buy with Prime: Amazon's merchant platform; Buy with Prime
  directly threatens Shopify merchants by pulling fulfillment + checkout to Amazon
- TikTok Shop: Social commerce; in-feed checkout; competing for merchant GMV especially
  in fashion/beauty/consumer goods; massive Gen Z reach
- Instagram/Facebook Shops: Meta's native commerce layer; checkout within social app
- Faire: B2B wholesale marketplace; competes with Shopify's wholesale/B2B features
- Bolt: One-click checkout competing with Shop Pay

---

## THREAT VECTOR 4: VC / STRATEGIC SIGNALS

Key investors and signals that indicate where next-gen commerce is heading:
- a16z, Sequoia, General Catalyst backing new commerce or payments infrastructure
- Stripe, Adyen, PayPal, or major tech making commerce/payments acquisitions
- New "headless commerce" or "composable commerce" platforms raising late-stage rounds
- AI-native commerce tools gaining significant merchant adoption

---

WHAT MAKES A FINDING RELEVANT TO SHOPIFY:
HIGH relevance:
- AI agent (ChatGPT, Gemini, Perplexity) launches or expands native checkout / buying capability
- Stripe acquires or merges with PayPal or another major payments company
- Adyen announces major expansion into SMB/mid-market competing directly with Shopify Payments
- Amazon "Buy with Prime" gains significant new merchant adoption or expands capabilities
- TikTok Shop reports major GMV milestone or U.S. expansion challenging Shopify merchants
- New agentic commerce protocol or standard (like MCP for payments) gains industry adoption
- Major merchant publicly leaves Shopify for a competitor platform
- PayPal / Stripe / Adyen launches a competing merchant platform or storefront product

MEDIUM relevance:
- BigCommerce, WooCommerce, or Adobe Commerce launches AI-powered features or raises funding
- BNPL (Klarna, Affirm) launches competing shopping discovery/app feature
- New headless/composable commerce startup raises Series B+ from top VC
- Social commerce (TikTok, Instagram) reports strong GMV growth or new merchant tools
- Browser vendors (Apple Safari, Google Chrome) add native checkout/payment features
- AI company announces shopping/commerce-related tool, plugin, or API

LOW relevance (exclude):
- Generic e-commerce market size reports with no competitive signal
- Small seed-stage commerce SaaS tools under $5M
- Logistics/shipping companies with no direct Shopify competition
- Pure B2B SaaS with no consumer commerce angle
"""

# Agentic commerce — highest priority watch list
AGENTIC_COMMERCE_SIGNALS = [
    "chatgpt shopping", "chatgpt checkout", "chatgpt buy",
    "gemini commerce", "gemini checkout", "gemini shopping",
    "perplexity buy", "perplexity commerce", "perplexity checkout",
    "ai agent checkout", "agentic commerce", "ai shopping agent",
    "mcp commerce", "model context protocol payments",
    "anthropic computer use shopping", "claude shopping",
]

# Payments competitors — high priority
PAYMENTS_COMPETITOR_NAMES = [
    "stripe", "adyen", "paypal", "braintree", "square", "block",
    "klarna", "affirm", "checkout.com", "apple pay", "google pay",
    "worldpay", "fiserv", "fis payments",
]

# Commerce platform competitors
PLATFORM_COMPETITOR_NAMES = [
    "bigcommerce", "woocommerce", "adobe commerce", "magento",
    "salesforce commerce", "wix", "squarespace", "tiktok shop",
    "buy with prime", "instagram shop", "bolt checkout",
]
