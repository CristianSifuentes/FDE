## Forward Deployed Engineer

A demo is a seed grown in a lab: perfect light, perfect soil, no weather. A **Forward Deployed Engineer** carries that seed into the real world, plants it inside the customer's own processes and data, and stays until it takes root. Not a visitor. A gardener who lives in the field.

```mermaid
flowchart LR
    DEMO((demo))

    subgraph FIELD[the customer's world]
        direction TB
        PROC(real processes) <-->|listens| FDE((FDE))
        FDE <-->|connects| DATA(internal data)
    end

    PROD(production)
    LIFE((daily use))

    DEMO -->|is planted| FIELD
    FIELD -->|takes root| PROD
    PROD -.->|lives in| LIFE

    classDef membrane fill:#ffffff,stroke:#222222,stroke-width:1px,color:#111111
    classDef seed fill:#111111,stroke:#888888,stroke-width:2px,color:#ffffff
    class PROC,DATA,PROD membrane
    class DEMO,FDE,LIFE seed
    style FIELD fill:none,stroke:#888888,stroke-width:1px,stroke-dasharray:4
```

---

## What an FDE does

- Listens before building: learns how the work really happens, not how the diagram says it happens
- Connects models and platforms to the customer's internal data
- Writes production code, not slides
- Stays through deployment until the system works on an ordinary Tuesday

---

## Why the role matters now

Palantir made the role famous. Today AI companies look for it everywhere, because the hardest distance in technology is the one between a brilliant demo and a system people trust every day.

---

## The mindset

**Close to the people, close to the problem, close to production. Software is only finished when it survives contact with reality.**

---

## Profile

📄 [Cristian Sifuentes · Forward Deployed Engineer (CV, PDF)](v4/Cristian_Sifuentes_CV-v4.pdf)

---

## Materials · v4 (current)

The same ten-station route as v2, with its data corrected, every result labelled as proven, estimated or pending, and four new annexes (measurement, work plan, operation, evaluation). What changed and why is on page 21 of the plan.

| File | What it is |
|---|---|
| 📄 [Executive summary (PDF)](v4/Resumen-ejecutivo-FDE-v4.pdf) | Two pages for a first conversation |
| 🗺️ [Plan estratégico FDE v4 (PDF)](v4/Plan-estrategico-FDE-v4.pdf) | 48 pages: ten stations, kit map and annexes A–P, fully clickable |
| 🧰 [Kit FDE v4 (Excel)](v4/Kit-FDE-v4.xlsx) | 19 sheets; each annex of the plan carries the letter of its sheet |
| 🤖 [Complaints agent · pilot (notebook)](v4/agente-reclamos-piloto-v4.ipynb) | Python with the Anthropic SDK: the model proposes, code checks, a person signs. 40 checks run without a key |
| 🔀 [After-sales with complaints agent (n8n workflow)](v4/posventa-agente-reclamos-v4.n8n.json) | The same agent as an n8n flow: router, Claude agent, memory and tools |
| 🧱 [ARCHITECTURE.md](v4/ARCHITECTURE.md) | Modules, decisions and known risks of the pilot |

How to run and regenerate everything: [v4/README.md](v4/README.md). The pilot uses fictitious data; its evaluation with Claude is still pending.

## Study guides

| Folder | What it is |
|---|---|
| 🧠 [Prompt engineering](prompt-engineering/guia-prompt-engineering-claude.md) | Guide and notes on prompting Claude, with links and validity notes |
| 🗂️ [Context engineering](context-engineering/guia-context-engineering-claude.md) | Guide on what goes in the context, where and when, with links and validity notes |

## Previous version · v2

[Plan v2 (PDF)](Plan-estrategico-FDE-v2.pdf) · [Kit (Excel)](Kit-FDE.xlsx) · [pilot notebook](agente-reclamos-piloto.ipynb) · [n8n workflow](posventa-agente-reclamos.n8n.json) · [CV](Cristian_Sifuentes_Final.pdf). Kept unchanged for reference.

---

Embedded, not distant.
Shipping, not presenting.
Staying until it lives.
