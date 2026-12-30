---
title: "Google Ads Now Connects to Gemini, Plus 5 More Marketing and AI Stories: December 31, 2026"
description: "Google Ads now connects to Gemini, Stripe is testing referral fees of up to 50% for AI shopping agents, and shoppers who used a store's own AI agent bought more."
date: 2026-12-31
type: "ai-news"
image: "/images/blog/google-ads-gemini-marketing-ai-news-december-31-2026/header.jpg"
imageAlt: "A marketer pointing toward her laptop while she talks with a colleague at an office desk"
author: "Taylor Corbett"
topic: "AI answers"
pullQuote: "An agent on your own site charges nothing per sale."
draft: false
seoTitle: "Google Ads Connects to Gemini, Plus 5 AI Marketing Stories"
seoDescription: "Google Ads now connects to Gemini, Stripe is testing referral fees for AI shopping agents, and four more marketing and AI stories from this week."
---

The story I'd pay most attention to this week is the price tag starting to appear on AI shopping agents. Stripe is testing a way for outside AI agents to charge stores a referral fee of up to 50% of each sale they send, while new Microsoft Clarity data shows shoppers who used a store's own AI agent bought at 6.4%, against 4.1% for similar shoppers who didn't. Google also connected Google Ads to Gemini, Zalando put a number on what size-aware recommendations are worth, OpenAI tightened where ChatGPT ads can appear, and Google's campaign translation tool jumped to 32 languages.

## 1. What can the Google Ads app in Gemini do?

Google added a new Google Ads Help page, [Gain insights into your Google Ads performance with the Connected App in Gemini](https://support.google.com/google-ads/answer/18990798?hl=en), which The PPC Times first spotted on December 19. It describes an optional link between a Google Ads account and Gemini, Google's AI assistant.

Once you connect them, you type @Google Ads followed by a question. [AdShift's summary of the page](https://adshift.co/changes/google-ads-connected-app-gemini-chat-insights-budget-pause/) says Gemini can then give you a plain summary of performance, tell you which campaigns are running and why others aren't (a disapproved ad, a billing problem or a paused status), and show recommendations with links to the right page in Google Ads. In eligible accounts, Gemini can also pause or resume a campaign or change a daily budget. It lists what will change and asks you to confirm first, and confirmed changes show up in the account's change history.

There are limits. The link only works with a personal Google account, not a work or school account, and Keep Activity has to be turned on in Gemini. Access matches your Google Ads permissions, so anyone who can edit the account in Google Ads may be able to change budgets from a chat. Google also warns that Gemini can make mistakes and that older chats may show outdated numbers.

For a small team, this is a faster way to answer "why isn't this campaign spending?" without clicking through five screens. I'd still check any number Gemini gives you against the Google Ads reports before acting on it, and I'd review who has edit access before connecting it.

## 2. How do Stripe's referral fees for AI shopping agents work?

![An online shop owner packing an order into a cardboard box in a bright studio](/images/blog/google-ads-gemini-marketing-ai-news-december-31-2026/packing-an-order.jpg)

Stripe processes payments for millions of online businesses, and it has been building the plumbing for AI agents to buy things on a shopper's behalf. Its [developer documentation](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens/referral-fees) now describes referral fees on shared payment tokens, the credential an agent presents to a store when it pays. The Information first reported the test on December 18, according to [eMarketer](https://www.emarketer.com/content/stripe-ai-shopping-agents-referral-fees-agentic-commerce-retailers).

An agent can attach a fee of anywhere from 0% to 50% of the purchase to each token. Stripe calculates the fee on the amount captured and bills it to the store, or the store's platform, separately each month, so the shopper's total doesn't change. Stores have to opt in, and the agent and the store agree on the rate before any tokens are issued. The feature is in private preview, and during the test, refunds and disputes don't reverse the fee, which means a store could pay a commission on an order that comes back.

Fifty percent is the most the field accepts, not a price anyone has announced. Still, it's the first documented way for an AI shopping agent to take a cut of the sales it sends, and it turns a vague question ("will AI agents send me customers?") into a specific one: what are those customers worth to you per order?

## 3. Did shoppers who used a store's own AI agent buy more?

They did, though the comparison comes with a caveat. Microsoft Clarity, Microsoft's free website analytics tool, also runs Brand Agents, AI assistants that stores put on their own websites to answer questions about sizes, delivery and discounts. On December 21 it published [holiday figures from 19,962 storefronts](https://clarity.microsoft.com/blog/brand-agents-black-friday) for Thanksgiving week, November 23 to 29.

Shoppers who used a Brand Agent converted at 6.4%, against 4.1% for a matched group of similar shoppers who didn't. Orders placed after a conversation held 2.72 items on average, against 2.24 for orders without one, which is about 21% more. Weekly Brand Agent users rose from 621,799 to 923,819.

Microsoft itself says these are observed differences, not proof that the agent caused the sales, because shoppers who start a conversation may already be closer to buying. [PPC Land pointed out](https://ppc.land/shoppers-who-used-a-stores-ai-bought-more-they-already-did) that the same table shows a similar gap in the three weeks before the holiday, when agent users converted at 4.8% against 3.0%.

So the honest reading is that shoppers who ask questions are good shoppers, and an agent that answers them well keeps them moving. That's still worth a lot, because the agent on your own site doesn't charge a referral fee.

<figure class="chart wp" data-type="ladder" data-kicker="Microsoft Clarity, 19,962 storefronts" data-title="Shoppers who used a store's own AI agent bought more often, before the holiday and during it" data-sub="Share of shoppers who bought">
<ul>
<li data-value="6.4" data-label="Used the agent, Thanksgiving week">6.4% of Brand Agent users bought in Thanksgiving week.</li>
<li data-value="4.8" data-label="Used the agent, the three weeks before">4.8% of Brand Agent users bought in the three weeks before.</li>
<li data-value="4.1" data-label="Similar shoppers, Thanksgiving week">4.1% of similar shoppers bought in Thanksgiving week.</li>
<li data-value="3" data-label="Similar shoppers, the three weeks before">3.0% of similar shoppers bought in the three weeks before.</li>
</ul>
<figcaption>Source: <a href="https://clarity.microsoft.com/blog/brand-agents-black-friday">Microsoft Clarity, Brand Agents production data</a></figcaption>
</figure>

## 4. What did Zalando learn from sorting results by size?

![A woman trying on a camel coat in front of a mirror beside an open delivery box](/images/blog/google-ads-gemini-marketing-ai-news-december-31-2026/trying-on-a-coat.jpg)

Zalando is one of Europe's largest online fashion retailers, selling in 29 markets. Its AI shopping assistant, the Zalando Assistant, had 22 million visitors in 2026, up from just over 2 million in its first two years, according to [Zalando's own announcement](https://corporate.zalando.com/en/technology/conversational-tool-lifestyle-agent-how-zalando-assistant-has-grown).

The assistant now recommends a size using brand size charts and each shopper's past purchases and returns, and it puts products available in the shopper's size first. Zalando says that ranking raised add-to-cart rates 4% in A/B testing. [Digiday adds](https://digiday.com/marketing/fashions-ai-shopping-agents-need-a-better-brief-from-brands) that Zalando hasn't shared the effect on completed purchases or returns.

Zalando also found that people write very differently to the assistant than to a search bar. Their questions run about three times longer than ordinary searches, and they ask more than two questions per conversation. For anyone writing product pages, that's a hint about what an agent needs to answer: full questions about fit, use and comparisons, not just keywords.

## 5. Where can't ChatGPT ads appear anymore?

![A man thinking at his kitchen table in the evening beside a laptop and a stack of envelopes](/images/blog/google-ads-gemini-marketing-ai-news-december-31-2026/bills-at-the-table.jpg)

OpenAI updated its [ad policies](https://openai.com/policies/ad-policies) on December 21 to say ChatGPT won't show ads next to content focused on sensitive health, legal or financial issues, "even if the question is phrased generally or doesn't identify who is affected." [Search Engine Roundtable](https://www.seroundtable.com/openai-ad-policy-no-ads-sensitive-health-legal-or-financial-issues-42817.html) reported the change the same day.

The policy gives examples for each area. On the legal side, that includes eviction, deportation, detention and loss of custody. On the financial side, it covers serious hardship such as being unable to afford essentials, debt in collections or losing benefits. Routine questions, like how to file a tax return or renew a visa, can still carry ads.

For banks, insurers, law firms and health brands, this narrows where ChatGPT ads can reach people. If you planned to advertise next to "what happens if I can't pay my credit card?", that placement is now off the table, even when the person asks about someone else.

## 6. How many languages can Google Ads translate a campaign into now?

![Three coworkers standing around a table and comparing printed pages](/images/blog/google-ads-gemini-marketing-ai-news-december-31-2026/reviewing-translations.jpg)

Google's [AI campaign translation tool for Search campaigns](https://support.google.com/google-ads/answer/17218209) now lists 32 target languages and regional variants, up from 10 in October, according to [PPC Land](https://ppc.land/googles-ad-translator-learns-22-new-languages-it-still-only-reads-english). The 22 additions include Japanese, Arabic, Hindi, Korean, Turkish and both Simplified and Traditional Chinese.

The tool is still in beta, and the original campaign has to be written in US English. Each translation becomes a new, separate Search campaign that keeps the original's budget and bids and starts paused. That's useful, but I'd set the budget yourself and have a fluent speaker read the ads and check the landing page before turning one on.

## How do the Stripe and store-agent stories connect?

Put them side by side and a choice comes into focus. An outside AI agent that sends you a shopper may soon ask for a percentage of the order. An agent on your own site charges nothing per sale, and Microsoft's data suggests the shoppers who use one buy more often and put more in the cart, even if part of that is because they were already close to buying.

Zalando shows what a good in-house agent does: it answers the question that blocks the sale. For Zalando that question is size. For a B2B software company it might be "does this integrate with what we already use?" or "what will this cost for a team of 40?"

<details>
<summary>Worked example: what a referral fee costs per order</summary>

Stripe's own example is an $80 order with a 5% referral fee, which comes to a $4 fee. At the 50% maximum, the same $80 order would cost $40 in fees. Because refunds don't reverse the fee during the test, an order that comes back still costs you the fee. Before you agree to any rate, compare it with what it costs you to win that customer another way, such as through your own ads or your own on-site agent.

</details>

## What should you watch next?

I'd watch three things. The first is whether any AI shopping agent publishes the referral rate it actually charges, since 50% is only the ceiling. The second is whether Microsoft or anyone else publishes data that separates what an on-site agent causes from who chooses to use it. The third is whether Google brings the Gemini connection to work accounts, which is where most agency and in-house teams manage their ads.

## What does this mean for you?

Before you agree to pay an outside agent per sale, build the one you own. List the questions shoppers ask before they buy, like size, fit, compatibility and returns. Put an agent on your product pages that answers those questions from your real product data. Then compare the conversion rate of shoppers who use it with the rest of your site, and only then decide what an outside agent's referral fee is worth to you.

If you want help working out which questions are holding up your buyers and how to answer them on your own site, that's the kind of work I do at Sonora.
