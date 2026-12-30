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

📄 [Cristian Sifuentes · Forward Deployed Engineer (CV, PDF)](v6/Cristian_Sifuentes_CV-v6.pdf)

---

## Materials · v6 (current)

The same ten-station route as v5, plus one change: the pilot agent now runs on **Claude Opus 5.5**, and it was evaluated from a Claude Code session, without the API: 12 of 12 cases passed in 2 of 2 runs with 0 invariants broken. That evaluation is **not blind** (the session knew the cases) and measures no tokens, so the API evaluation is still pending. Cost figures were recalculated for the new model price. What changed is on page 21 of the plan and in [the v6 intention](v6/intencion-modelo-opus-5-5.md).

| File | What it is |
|---|---|
| 📄 [Executive summary (PDF)](v6/Resumen-ejecutivo-FDE-v6.pdf) | Two pages for a first conversation |
| 🗺️ [Plan estratégico FDE v6 (PDF)](v6/Plan-estrategico-FDE-v6.pdf) | 52 pages: ten stations, kit map and annexes A–Q, fully clickable |
| 🧰 [Kit FDE v6 (Excel)](v6/Kit-FDE-v6.xlsx) | 20 sheets; each annex of the plan carries the letter of its sheet |
| 🤖 [Complaints agent · pilot (notebook)](v6/agente-reclamos-piloto-v6.ipynb) | Python with the Anthropic SDK and Claude Opus 5.5: the model proposes, code checks, a person signs. 40 checks run without a key |
| 🧪 [In-session evaluation evidence](v6/evidencia-piloto-en-sesion.json) | 24 conversations with every request and answer kept; marked not blind |
| 🔀 [After-sales with complaints agent (n8n workflow)](v6/posventa-agente-reclamos-v6.n8n.json) | The same agent as an n8n flow: router, Claude agent, memory and tools |
| 🧩 [Complaints agent · layered C# (.NET 10)](arquitectura/ejemplo) | The same agent with Clean Architecture: Claude behind a port, 25 model-free tests, architecture rules that fail when the design is broken |
| 🧱 [ARCHITECTURE.md](v6/ARCHITECTURE.md) | Modules, quality scenarios, decisions with review conditions, and known risks of the pilot |

How to run and regenerate everything: [v6/README.md](v6/README.md). The pilot uses fictitious data.

## Study guides

| Folder | What it is |
|---|---|
| 🧠 [Prompt engineering](prompt-engineering/guia-prompt-engineering-claude.md) | Guide and notes on prompting Claude, with links and validity notes |
| 🗂️ [Context engineering](context-engineering/guia-context-engineering-claude.md) | Guide on what goes in the context, where and when, with links and validity notes |
| 🏛️ [Software architecture](arquitectura/guia-arquitectura-claude.md) | 13 chapters on building Claude systems someone else can understand, change and operate, with a runnable C# example ([PDF](arquitectura/guia-arquitectura-claude.pdf)) |

## Previous versions

**v5:** [plan (PDF)](v5/Plan-estrategico-FDE-v5.pdf) · [kit](v5/Kit-FDE-v5.xlsx) · [README](v5/README.md). Kept unchanged.

**v4:** [plan (PDF)](v4/Plan-estrategico-FDE-v4.pdf) · [kit](v4/Kit-FDE-v4.xlsx) · [README](v4/README.md). Kept unchanged.

**v2:** [Plan v2 (PDF)](Plan-estrategico-FDE-v2.pdf) · [Kit (Excel)](Kit-FDE.xlsx) · [pilot notebook](agente-reclamos-piloto.ipynb) · [n8n workflow](posventa-agente-reclamos.n8n.json) · [CV](Cristian_Sifuentes_Final.pdf). Kept unchanged for reference.

---

Embedded, not distant.
Shipping, not presenting.
Staying until it lives.
