# Govern AI models and agents through an API gateway — lab files

This folder supports the modular **Govern AI models and agents through an API gateway** lab
(instruction pages in `Instructions/Exercises/G*.md`). The lab is a repackaging of the Citadel
AI Governance Hub workshop into standalone-by-default task pages — it **reuses the existing
deployment templates, scripts, and validation notebooks** rather than duplicating them.

## Where the actual lab assets live

Everything you run in the tasks already exists in the repository:

| Task | Reuses |
| --- | --- |
| Getting started | `azd up` (`bicep/infra/`, `azure.yaml`) and `workshop/scripts/deploy-spoke-foundry.*` |
| Task 1 | `workshop/1. llm-backend-onboarding-runner.ipynb`, `workshop/2. citadel-universal-llm-api-all-models-tests.ipynb` |
| Task 2 | `workshop/3. citadel-access-contracts-tests.ipynb` |
| Task 3 | Observability portal steps + `workshop/scripts/import-model-pricing.py` |
| Task 4 | `workshop/5. citadel-pii-processing-tests.ipynb` |
| Task 5 | `workshop/4. citadel-agent-frameworks-tests.ipynb`, `workshop/6. citadel-unified-ai-api-tests.ipynb` |
| Task 6 | `workshop/7. citadel-hosted-agent-with-agt.ipynb`, `workshop/8. publish-and-use-a2a-endpoint.ipynb` |
| Task 7 | `workshop/9. publish-and-use-hr-mcp-via-apim.ipynb` + `workshop/mcp-hr/scripts/*` |

The notebooks each discover the resource names and endpoints they need from your `azd`
environment at runtime, so there is no per-task configuration to copy around.

## This folder

```
Labfiles/G-govern-ai-through-a-gateway/
  README.md            # this file
  .env.example         # optional overrides (the notebooks read azd env by default)
  setup/
    check_env.py       # per-task preflight: checks tools + azd environment, no network calls
```

## Preflight check

Before starting a task, confirm your tools and deployment are ready. Run this from the
`Labfiles/G-govern-ai-through-a-gateway` folder:

```
python setup/check_env.py --task 1
```

Swap `1` for the task you're about to start (1–7). The script only reads your local `azd`
environment files and checks your `PATH` — it never changes anything and never calls Azure.

## Environment variables

The workshop notebooks read their configuration from your **azd environment** (`azd env
get-values`), so you normally don't set anything by hand. `.env.example` documents the optional
overrides a few notebooks honor (for example, the `A2A_*` and `AGENT_CARD_*` settings in Task 6).
Copy it to `.env` only if you want to override a default:

```
copy .env.example .env
```

## Cleanup

Remove everything after the lab, in order (see the [lab overview](../../Instructions/Exercises/G-govern-ai-through-a-gateway.md#clean-up)):

1. If you ran Task 7: `pwsh -File ../../workshop/mcp-hr/scripts/teardown-hr-mcp.ps1`
2. Tear down the hub: `azd down --purge --force`
3. Delete any spoke resource groups in the Azure portal.
