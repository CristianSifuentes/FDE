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

### Other meanings of FDE

- **Fiesta de egresados**: informal Spanish for a graduation party, common in the Southern Cone.
- **Fault Detection and Exclusion**: a GPS/aviation function, linked to RAIM, that detects and removes a faulty satellite so navigation can continue.
- Not to be confused with **FED**, the SAT's electronic refund form in Mexico.

---

Embedded, not distant.
Shipping, not presenting.
Staying until it lives.
