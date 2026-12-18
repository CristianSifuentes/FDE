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

📄 [Cristian Sifuentes · Forward Deployed Engineer (CV, PDF)](Cristian_Sifuentes_Final.pdf)

---

## Materials

| File | What it is |
|---|---|
| 🗺️ [Plan estratégico FDE v2 (PDF)](Plan-estrategico-FDE-v2.pdf) | Ten-station route from intent to a closed task: understand people first, pick the right-sized solution, then build, harden and measure |
| 🧰 [Kit FDE (Excel)](Kit-FDE.xlsx) | Working templates that accompany the plan |
| 🤖 [Agente de reclamos · piloto (notebook)](agente-reclamos-piloto.ipynb) | The pilot: implements the complaints-agent spec and architecture on simulated online-store data |
| 🔀 [Posventa con agente de reclamos (n8n workflow)](posventa-agente-reclamos.n8n.json) | The same agent as an n8n flow: classifier, Claude agent, memory and tools. Import it into n8n |

---

Embedded, not distant.
Shipping, not presenting.
Staying until it lives.
