---
lab:
    title: 'Govern AI models and agents through an API gateway'
    description: 'Deploy the Citadel AI Governance Hub, then govern every model, access contract, and agent through a single API Management gateway: onboard backends, enforce model RBAC and quotas, observe usage and cost, mask PII, and publish governed agents and MCP tools. A modular lab you can complete end to end or one task at a time.'
    level: 300
    concepts: 'AI governance, API Management gateway, access contracts, observability, PII protection, agent governance'
    duration: 300
    islab: true
    status: 'draft'
---

<!--
PILOT NOTE (remove before publishing):
This is the new modular lab template (Core + Optional tasks) applied to the Citadel AI
Governance Hub workshop. It repackages the existing `workshop/` deploy-and-validate flow
(azd + Jupyter notebooks) into standalone-by-default task pages — it does NOT change the
pedagogy. Each task reuses the existing notebooks and scripts under `workshop/` rather than
duplicating them. Setup lives in G0-getting-started.md; each task (G1–G7) is its own page so
it can be completed on its own. Per-task preflight lives in
Labfiles/G-govern-ai-through-a-gateway/setup/check_env.py.
-->

# Govern AI models and agents through an API gateway

**Difficulty** ▰▰▰▰▱ **L400**  (filled bars out of 5; **L100** beginner → **L500** expert)

When every team in an enterprise wants to use generative AI, the hard problem isn't calling a
model — it's *governing* those calls: controlling who can use which model, capping spend,
masking sensitive data, and proving what happened. In this lab you deploy the **Citadel AI
Governance Hub** and put a single **Azure API Management** gateway in front of every model and
agent, then use it to enforce and observe real governance controls.

<style>
/* "Ask the Warden" just-in-time concept blocks */
details.concept { margin:.6rem 0 1rem; }
details.concept > summary { display:inline-block; cursor:pointer; list-style:none;
  font-size:.85em; font-weight:600; color:#0969da; background:#0969da12;
  border:1px solid #0969da33; border-radius:999px; padding:.2em .7em; }
details.concept > summary::-webkit-details-marker { display:none; }
details.concept > summary::before { content:"\1F3F0  Ask the Warden: "; font-weight:700; }
details.concept > summary:hover { background:#0969da; color:#fff; border-color:#0969da; }
details.concept[open] > summary { border-bottom-left-radius:0; border-bottom-right-radius:0; }
details.concept .concept-body { border:1px solid #0969da33; border-top:none;
  border-radius:0 8px 8px 8px; padding:.6rem .9rem; background:#fff; font-size:.95em; }
</style>

<details markdown="1" class="concept">
<summary>What is an AI governance hub?</summary>
<div class="concept-body" markdown="1">

An **AI governance hub** is a shared platform that every workload calls *through* instead of
calling AI models directly. Citadel implements it as a **hub-and-spoke**: the **hub** is an
API Management gateway plus observability, policy, and platform services; each **spoke** is a
workload (an Azure AI Foundry project) that consumes AI only through the hub. Because every
call flows through one place, governance is centralized — one place to enforce access
contracts, mask PII, apply content safety, rate-limit, and meter token usage.

<a href="https://review.learn.microsoft.com/training/modules/govern-ai-scale/?branch=pr-en-us-55503" target="_blank" rel="noopener">Learn more &rarr;</a>

</div>
</details>

**Your scenario:** you're a platform engineer at **Citadel**, a company that runs a central AI
platform for every product team. Teams keep spinning up their own model connections with no
spend limits, no data protection, and no audit trail. Your job is to stand up the **Citadel AI
Governance Hub** so those teams consume AI *through the gateway* — governed, metered, and
observable — and then prove each control works.

You'll start with the **Core** tasks that get you to a working, governed AI gateway as quickly
as possible. From there, a set of **Optional** tasks lets you go deeper into the governance
capabilities that matter most to you.

> **Note**: Some of the technologies used in this lab are in preview or in active
> development. You may experience some unexpected behavior, warnings, or errors.

## What you'll learn

By completing the **Core** tasks of this lab, you'll be able to:

- **Onboard AI backends and route through the gateway** so every model call goes through the
  Citadel **Universal LLM API** in API Management instead of hitting a model endpoint directly.
- **Enforce access contracts** that pin each workload to specific models (model-level RBAC) and
  cap its token spend with per-minute and quota limits.
- **Observe usage, cost, and throttling** across APIM Analytics, Application Insights, and
  Cosmos DB, so you can see exactly who called which model and what it cost.

The **Optional** tasks let you additionally:

- **Protect sensitive data** by masking or blocking **PII** in prompts at the gateway.
- **Govern agent frameworks** and route Microsoft Agent Framework, Foundry SDK, and LangChain
  agents through the gateway, and test the multi-provider **Unified AI API**.
- **Publish and govern a hosted agent** and expose it as a governed **Agent-to-Agent (A2A)**
  endpoint.
- **Publish and govern an MCP server**, exposing HR tools through APIM with a rate-limited
  access contract.

## How this lab is organized

This lab is **modular**. Every task shares one deployment (`azd up`), one `azd` environment, and
one Python environment, so you can work through it end to end **or complete any single task on
its own**.

1. **Start with [Getting started](G0-getting-started.md)** — register resource providers,
   deploy the Citadel hub and a sample spoke with `azd up` plus one script, and set up your
   Python environment. You only do this once.
2. **Do any task below.** Each task page opens with a *"Starting here on its own?"* callout that
   tells you exactly what it needs (the deployed hub, an access contract from an earlier task,
   and so on), so you can jump straight in.

## Lab at a glance

Complete the **Core** tasks first (about **1 hour** of hands-on time after deployment) — they
end with a working, governed AI gateway you can see usage and cost flowing through. Then expand
any **Optional** tasks that interest you. The full lab, including all optional tasks, takes about
**3 hours** of hands-on time on top of the one-time `azd up` deployment.

| Section | Task | Difficulty | Time |
| --- | --- | --- | --- |
| **Core** | [Task 1 – Onboard AI backends and call the Universal LLM API](G1-onboard-backends-and-universal-llm-api.md) | ▰▰▰▱▱ L300 | ~25 min |
| **Core** | [Task 2 – Enforce access contracts with model RBAC and quotas](G2-enforce-access-contracts.md) | ▰▰▰▱▱ L300 | ~20 min |
| **Core** | [Task 3 – Observe usage, cost, and throttling](G3-observe-usage-and-cost.md) | ▰▰▱▱▱ L200 | ~20 min |
| *Optional* | [Task 4 – Protect sensitive data with PII policies](G4-protect-data-with-pii-policies.md) | ▰▰▰▱▱ L300 | ~25 min |
| *Optional* | [Task 5 – Govern agent frameworks and the Unified AI API](G5-govern-agent-frameworks-and-unified-ai-api.md) | ▰▰▰▰▱ L400 | ~35 min |
| *Optional* | [Task 6 – Publish and govern a hosted agent and an A2A endpoint](G6-publish-hosted-agent-and-a2a.md) | ▰▰▰▰▱ L400 | ~40 min |
| *Optional* | [Task 7 – Publish and govern an HR MCP server through APIM](G7-publish-hr-mcp-via-apim.md) | ▰▰▰▰▱ L400 | ~40 min |

> ⏳ **Deployment dominates the clock.** The one-time `azd up` (plus the spoke script) in
> [Getting started](G0-getting-started.md) takes about **30–45 minutes** and is a prerequisite
> for every task. Kick it off first and read ahead while it runs.

**Choosing your path** — pick the tasks that fit the time you have:

- **Core only (~1 hr):** do Tasks 1–3. You'll have a governed gateway with access contracts and
  full observability.
- **Core + governance controls (~2 hr):** also do **Task 4** (PII) and **Task 5** (agent
  frameworks + Unified AI API).
- **Everything (~3 hr):** add **Task 6** (hosted agent + A2A) and **Task 7** (HR MCP via APIM).

> **One gateway, growing governance**: every task routes through the same Citadel API Management
> gateway you deploy once. Each task adds a new control on top of it — an access contract, a PII
> policy, a governed agent — so you're always building on the same governed platform, never
> starting over.

## Two ways to consume the gateway

Citadel's API Management gateway deliberately exposes **more than one API surface**, and this lab
shows you the main ones:

- **The Universal LLM API** (`/models`) — a single OpenAI-compatible endpoint that routes to the
  right backend based on the `model` field in the request body. This is the surface you onboard
  and test in **Task 1**, and the one most workloads use.
- **The Unified AI API** (`/unified-ai`) — a multi-provider wildcard surface that accepts Azure
  OpenAI, Foundry inference, Responses API, and Gemini-style paths through one gateway, enforcing
  path rules and model access along the way. You test this in **Task 5**.

Neither is "more correct" — they're different levels of abstraction over the same governed
backends. Seeing the Universal LLM API first is what makes the Unified AI API's flexibility
meaningful later.

## Summary

Across this lab you:

- **Onboarded AI backends** and routed every model call through the Citadel Universal LLM API.
- **Enforced access contracts** that pin workloads to specific models and cap their token spend.
- **Observed** usage, cost, and throttling across APIM, Application Insights, and Cosmos DB.
- (Optionally) **masked and blocked PII** at the gateway, **governed agent frameworks** and the
  **Unified AI API**, and **published governed agents** as A2A and MCP endpoints.

Together these show the core idea of AI governance at scale: put every model and agent behind one
gateway, and you get one place to control **access**, protect **data**, and prove **what
happened**.

## Clean up

If you're finished, remove the deployed resources to avoid ongoing Azure costs. Do this **in
order** — tear down the optional MCP resources first (if you ran Task 7), then the hub, then any
spokes.

1. **If you ran Task 7 (HR MCP)**, tear down its resources first because they live inside the
   shared hub network:

    ```
    pwsh -File ./workshop/mcp-hr/scripts/teardown-hr-mcp.ps1
    ```

1. **Tear down the Citadel hub** deployed by `azd up`:

    ```
    azd down --purge --force
    ```

1. **Delete any spoke resource groups** manually in the [Azure portal](https://portal.azure.com)
   — the spoke script deploys them separately, so `azd down` doesn't remove them. Look for
   resource groups named like `<hub-rg>-spoke-1`.

> **Important**: The `--purge` flag permanently removes soft-deleted resources (Key Vault,
> Cognitive Services). Verify in the portal that the hub and spoke resource groups are gone.
