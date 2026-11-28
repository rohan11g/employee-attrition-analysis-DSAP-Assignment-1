# Project Workflow Diagram

```mermaid
flowchart TD
    A[Business Understanding] --> B[Problem Definition]
    B --> C[Dataset Collection]
    C --> D[Dataset Understanding]
    D --> E[Data Quality Assessment]
    E --> F[Exploratory Data Analysis]
    F --> G[Feature Analysis]
    G --> H[Problem Formulation]
    H --> I[Ethical Assessment]
    I --> J[Project Planning]
    J --> K[Future Model Development]
    K --> L[Evaluation]
    L --> M[Business Recommendations]

    subgraph THIS_ASSIGNMENT [Completed in this assignment]
        A
        B
        C
        D
        E
        F
        G
        H
        I
        J
    end

    subgraph FUTURE [Future phases - not done here]
        K
        L
        M
    end

    style K stroke-dasharray: 5 5
    style L stroke-dasharray: 5 5
    style M stroke-dasharray: 5 5
```

GitHub renders this diagram automatically. Dashed boxes are future work. To export an image, paste the code into https://mermaid.live.
