# Kevin Indig — Synthetic personas for AI tracking (avoid circular logic)

- **Author:** [Kevin Indig](https://www.linkedin.com/in/kevinindig/)
- **Post URL:** https://www.linkedin.com/posts/kevinindig_many-teams-apply-circular-logic-when-building-activity-7427698122018988032-fAN1
- **Approx. age on capture:** ~2mo
- **Captured:** 2026-04-18

## Annotation

Frames **measurement design** for AI visibility: persona cards grounded in support/CRM/reviews—not prompt logs—plus intent ladders (JTBD, constraints, success metrics, decision criteria, vocabulary). Strong playbook input for how to pair AI-generated content programs with **evaluation harnesses** that do not fool teams into false confidence.

## Post text (as shown publicly)

Many teams apply circular logic when building synthetic personas for AI tracking. They attempt to construct the persona using existing prompt data, which limits the output to what they already know. To accurately simulate how a segment interacts with an AI model, you must start with the user's information needs rather than their queries. The persona should translate those needs into likely prompts. An effective persona card requires five specific fields derived from high-intent data sources like support tickets, CRM transcripts, and reviews:

1. Job-to-be-done: The real-world task being attempted, such as "fix problem Y" rather than "learn about X".
2. Constraints: Factors like time pressure, compliance requirements, or budget limits that shape search behavior.
3. Success metric: Whether the user is looking for directional confidence or reproducible specifics.
4. Decision criteria: The proof and structure required for the user to trust the information.
5. Vocabulary: The natural terms and phrasing used, which often differ from marketing language.

Once established, these fields allow the generation of prompt variations across low, medium, and high intent levels. These personas serve best as exploration and filtering tools. They narrow a wide set of options to a shortlist of finalists. However, they are susceptible to bias and require high-quality input data to avoid poor results.

Kevin notes he shared implementation detail in that week’s **Growth Memo** (see Kevin’s site / newsletter for the full issue).
