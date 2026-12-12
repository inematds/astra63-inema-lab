# GPT-6.3 Astra · What did the AI notice?

[![Astra](guia/assets/banner-en.jpg)](https://inematds.github.io/astra63-inema-lab/guia/en/)

[PT](README.md) · [EN](README.en.md) · [ES](README.es.md) · [Guide](https://inematds.github.io/astra63-inema-lab/guia/en/) · [Build from scratch](PLAYBOOK.en.md) · [Open the kit in Portuguese](https://inematds.github.io/astra63-inema-lab/kit/)

In a sample of 22 records, a missing word changed the decision. See how a simple adjustment matched the AI.

A local rule got 21 of 22 cases right. GPT-6.3 Astra got all 22 right across three orderings. After we adjusted the rule in response to the error, it matched Astra on this sample.

## The process from start to finish

1. 🧠 Open the example in your browser · `kit/index.html`
2. ⚙️ Check the expected result · Choose an answer and reveal the explanation. Open the CSV and compare case 16 across the five prediction columns.
3. 🤖 Compare with a different input · Attach kit/resultados.csv. Count the correct entries in each column against the answer key. Show the IDs where results differ and report the later adjustment separately. Do not treat the three orderings as 66 independent records.

## Limits

The revised rule also got all 22 right after we used the error to revise it. Reordering the same rows doesn't create independent cases. We need new data. We ran the test with Codex at medium effort and with no tools available for the task. We did not measure subscription savings, video recovery, or productivity gains. No production systems were modified.

[OpenAI · GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)

[A · B · C · D — INEMA Lab (PT)](EXPERIMENTOS.md)

<!-- VIDEO: astra63-inema-lab -->
