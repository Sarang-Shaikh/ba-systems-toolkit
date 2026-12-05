# Tool Selection: Zapier, n8n, Airtable, Make

> Pick the tool by the shape of the work, not by habit. Confirm current plan limits and pricing with each vendor before committing.

## 1. At a glance

| Aspect | Zapier | n8n | Airtable | Make |
|---|---|---|---|---|
| What it is | Hosted trigger and action automation | Workflow engine, cloud or self-hosted | Database with views, forms and built-in automations | Hosted visual scenario builder |
| Best at | Connecting SaaS apps fast | Complex logic, AI agents, data control | Being the operational data store | Branching scenarios at lower cost per step |
| Who builds | Business users | Technical BA or developer | Business users | Power users |
| Hosting | Vendor cloud | Vendor cloud or your own | Vendor cloud | Vendor cloud |
| Code steps | Limited JavaScript and Python | Full JavaScript and Python nodes | Scripting extension | Limited |
| AI agent support | AI actions and agents | Native agent, tool and memory nodes | AI fields and assistants | AI modules |
| Cost driver | Tasks per month | Executions, or your own infrastructure | Seats and records | Operations per month |

## 2. Decision table

| If the need is | Choose | Because |
|---|---|---|
| 2 to 5 SaaS apps, linear steps, live this week | Zapier | Largest connector library, lowest setup effort |
| Data must stay in your environment | n8n self-hosted | You control where data is processed |
| Loops, branches, retries, custom API calls | n8n | Full control flow and HTTP nodes |
| LLM agent with tools and memory | n8n | Agent nodes plus any API as a tool |
| A team needs a shared tracker with forms and views | Airtable | The data model is the product |
| High step volume on a budget | Make or n8n | Cheaper per operation than per-task pricing |
| Core transactional system | None of these | Build it properly. Automate around it |

## 3. Scoring sheet

Score 1 to 5. Worked example: AI triage for a shared support inbox, 350 emails a day.

| Criterion | Weight | Zapier | n8n | Make |
|---|---|---|---|---|
| Logic complexity needed | 25% | 2 | 5 | 4 |
| Data control | 20% | 2 | 5 | 2 |
| Speed to first version | 15% | 5 | 3 | 4 |
| Cost at 10,000 runs a month | 20% | 2 | 5 | 4 |
| Team can maintain it | 20% | 5 | 3 | 4 |
| **Weighted total** | 100% | **3.05** | **4.30** | **3.60** |

## 4. Common combinations

| Stack | Pattern |
|---|---|
| Airtable plus Zapier | Airtable holds the records. Zapier moves data in and out |
| Airtable plus n8n | Airtable is the back office. n8n runs the logic and AI steps |
| n8n plus Postgres or Supabase | When the data outgrows a spreadsheet-style base |
| n8n plus WhatsApp Business Platform | Webhook in, logic and AI in n8n, template or reply out |

## 5. When to leave no-code

| Signal | Meaning |
|---|---|
| Workflow has 40+ nodes | It is an application. Split it or build it |
| The same logic is copied in 5 workflows | Needs a shared service |
| Failures are found by customers | Needs monitoring and alerting first |
| Monthly automation bill exceeds a developer day | Re-cost against building |
| Regulated data flows through it | Needs security review and audit logs |
