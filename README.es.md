# GPT-6.3 Astra · ¿Qué detectó la IA?

[![Astra](guia/assets/banner-es.jpg)](https://inematds.github.io/astra63-inema-lab/guia/es/)

[PT](README.md) · [EN](README.en.md) · [ES](README.es.md) · [Guía](https://inematds.github.io/astra63-inema-lab/guia/es/) · [Construir desde cero](PLAYBOOK.es.md) · [Abrir el kit en portugués](https://inematds.github.io/astra63-inema-lab/kit/)

En 22 registros seleccionados, una palabra ausente cambió la decisión. Mira en qué caso un ajuste sencillo igualó el resultado de la IA.

Una regla local acertó 21 de 22 casos. GPT-6.3 Astra acertó los 22 en tres órdenes distintos. Al ajustar la regla después del error, igualó el resultado en esa muestra.

## El proceso, de principio a fin

1. 🧠 Abre el ejemplo en el navegador · `kit/index.html`
2. ⚙️ Comprueba el resultado esperado · Elige una respuesta y revela la explicación. Abre el CSV y compara el caso 16 en las cinco columnas de predicción.
3. 🤖 Compara con otros datos de entrada · Adjunta kit/resultados.csv. Cuenta los aciertos de cada columna comparándola con las respuestas correctas. Muestra los identificadores donde hay discrepancias y presenta por separado el ajuste posterior. No trates los tres ordenamientos como 66 registros independientes.

## Límites

La regla revisada también acertó los 22 casos después de conocer el error. Repetir las mismas filas en otro orden no crea casos independientes. Necesitamos datos nuevos. La prueba se hizo con Codex en el nivel de esfuerzo medio y sin usar herramientas para la tarea. No medimos el ahorro en la suscripción, la recuperación de videos ni el aumento de productividad. No se modificó ningún sistema de producción.

[OpenAI · GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)

[A · B · C · D — INEMA Lab (PT)](EXPERIMENTOS.md)

<!-- VIDEO: astra63-inema-lab -->
