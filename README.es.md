# Astra INEMA Lab · ¿IA o una regla simple? La prueba de las 22 fallas

[![¿Error o espera? La prueba de las 22 fallas](guia/assets/banner-es.jpg)](https://inematds.github.io/astra63-inema-lab/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Una prueba real de INEMA para quienes reciben avisos de falla y no saben si necesitan IA para entenderlos. Les dimos 22 avisos de nuestros robots de video a una regla simple que busca palabras y a GPT-6.3 Astra, la IA de OpenAI. La regla acertó 21 y la IA acertó 22. Después de ver el error, ajustamos la regla y ambas empataron en esta muestra. Tienes el caso para probarlo en el navegador, la hoja de cálculo con las decisiones y una instrucción lista para repetir la prueba con tus propios avisos.

## 📖 Guía de uso

Guía completa **https://inematds.github.io/astra63-inema-lab/guia/es/**

[Prueba el caso en el navegador](https://inematds.github.io/astra63-inema-lab/kit/) (el kit y `EXPERIMENTOS.md` están en portugués).

<!-- VIDEO: astra63-inema-lab -->

## Empieza pegando esta instrucción en tu IA

```text
Lee el repositorio https://github.com/inematds/astra63-inema-lab (README, EXPERIMENTOS.md, kit/resultados.csv y kit/regra.py). Primero, vuelve a contar los aciertos de cada columna comparándola con la clave de respuestas. Muéstrame en qué casos hubo errores y explícamelos con palabras sencillas. No cuentes los tres órdenes como si fueran 66 avisos distintos.

Luego, ayúdame a repetir la prueba con mis avisos de falla, sin cambiar ninguno de mis sistemas:
1. Pídeme unos 20 avisos de fallas que ya ocurrieron y recuérdame que oculte los nombres, teléfonos y códigos.
2. Pídeme que escriba la causa correcta de cada aviso en un archivo solo mío, sin mostrártelo todavía.
3. Crea una regla simple basada en palabras, con las mismas explicaciones de causa que usarás tú. Después, clasifica tú también los mismos avisos y muéstrame las dos listas terminadas.
4. Solo entonces pídeme mi archivo. Haz una tabla con los aciertos de cada uno y los casos en que no coincidieron.
5. Dime qué no demuestra esta prueba y qué habría que probar con un grupo nuevo de avisos antes de hacer cualquier cambio.
Espera a que te diga que sí antes de crear archivos.
```

## Límites

- La comparación no fue igual para los dos: la IA recibió una explicación de cada causa, y la de espera decía "avatar pendiente" (ver `kit/pedido.txt`, en portugués). El caso 16, que explica toda la diferencia, era sobre un avatar. La regla inicial no tenía esa pista.
- El repositorio guarda las respuestas de cada ronda, no el orden usado.
- Es una sola muestra con 22 avisos del 5 al 11 de diciembre de 2026. Los tres órdenes usan los mismos avisos y no cuentan como 66 casos.
- Ajustamos la regla después de conocer el error. Falta probarla con avisos nuevos.
- Usamos la IA a través de Codex, con esfuerzo medio y sin herramientas. No medimos costos, tiempo, ahorro ni productividad.
- No modificamos ningún sistema en producción. Los avisos originales son internos y no se publicaron.

## Cuánto cuesta

La guía y el kit son gratuitos, y ver el caso en el navegador no cuesta nada. Para probar tus avisos, usas Claude Code o Codex con la suscripción que ya tengas; consulta el precio en el sitio oficial. El kit no usa clave de API ni cobra por uso.

- **🧠 IA:** Lee el repositorio, vuelve a contar los aciertos, arma la regla por palabras, clasifica tus avisos y compara las respuestas. Esto gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** La página del caso y el marcador funcionan en el navegador. La regla simple y el conteo de los aciertos se ejecutan en Python en tu computadora. Nada de esto gasta IA.

## Qué incluye el kit

Este kit te ayuda a probar, con avisos de fallas que ya se resolvieron, si basta con una regla simple que busca palabras o si vale la pena usar una IA, antes de cambiar cualquier sistema. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[El caso en que discreparon](kit/index.html)**: muestra un fragmento de un aviso real, te deja elegir la causa y luego explica por qué se equivocó la regla.
- **[Puntuación que se actualiza en la página](kit/index.html)**: vuelve a contar los aciertos de cada columna cuando editas la hoja de cálculo de los 22 avisos y señala los casos en que las respuestas difieren.
- **[Hoja de cálculo con las 22 decisiones](kit/resultados.csv)**: incluye la causa correcta de cada aviso y las respuestas de la regla inicial, de las tres rondas de la IA y de la regla ajustada.
- **[Pedido listo para copiar en tu IA](README.es.md)**: guía a tu IA paso a paso para volver a contar los aciertos y repetir la prueba con unos 20 avisos tuyos.
- **[Regla simple en dos versiones](kit/regra.py)**: busca palabras en el aviso y devuelve la causa. Incluye el código en Python de la versión inicial y de la que se ajustó después del error.

**Qué más incluye**

- **[Instrucción que recibió la IA en la prueba](kit/pedido.txt)**: muestra el texto con el que se pidió a la IA que clasificara los avisos, con las ocho causas posibles y la pista que le dio ventaja.
- **[Informe de las cuatro pruebas del día (en portugués)](EXPERIMENTOS.md)**: explica el resultado y el límite de cada prueba y te dice qué medir antes de cambiar un servicio.
- **[Hoja de cálculo de las otras tres pruebas](kit/pilotos.csv)**: reúne en 17 filas la respuesta esperada y las respuestas de la IA sin imagen y con imagen.
- **[Manual para construir la página desde cero](PLAYBOOK.es.md)**: te enseña a rehacer la página del caso con el código completo, un pedido para la IA y una prueba para comprobar que funciona.

---

## Instalación técnica

Necesitas un navegador. Para ejecutar el kit de forma local, también necesitas `git` y Python 3. No se usa ninguna clave de API.

```sh
git clone https://github.com/inematds/astra63-inema-lab.git
cd astra63-inema-lab
python3 -m http.server 8091 --bind 127.0.0.1
```

Abre http://127.0.0.1:8091/kit/

| Archivo | Qué es |
|---|---|
| `kit/index.html` | el caso 16 interactivo y el recuento hecho a partir de la hoja de cálculo |
| `kit/resultados.csv` | las 22 decisiones, con las respuestas correctas, la regla, las tres rondas de la IA y la regla ajustada |
| `kit/regra.py` | la regla inicial (`classificar`) y la ajustada (`ajustada`) |
| `kit/pedido.txt` | la instrucción enviada a la IA |
| `kit/pilotos.csv` | las otras pruebas del mismo día, explicadas en `EXPERIMENTOS.md` |

Vuelve a contar los aciertos para verificar el resultado.

```sh
python3 -c "import csv; r=list(csv.DictReader(open('kit/resultados.csv'))); [print(c, sum(x[c]==x['gabarito'] for x in r), 'de', len(r)) for c in ('regra','astra1','astra2','astra3','ajuste_posterior')]"
```

El resultado esperado es `regra 21 de 22` y `22 de 22` en las otras cuatro columnas.

## El proceso, de principio a fin

1. 🧠 Seleccionar avisos reales y ocultar nombres y códigos · se hizo a mano y los originales son internos
2. 🧠 Escribir las respuestas correctas antes de recibir las de la regla y la IA · columna `gabarito` de `kit/resultados.csv`
3. ⚙️ Aplicar la regla simple · funciones en `kit/regra.py`
4. 🤖 Pedirle a la IA que clasifique los avisos en tres órdenes diferentes · texto en `kit/pedido.txt`, a través de Codex
5. ⚙️ Contar y comparar · comando de prueba de arriba
6. 🧠 Revisar dónde discreparon · caso 16 en `kit/index.html`

[PLAYBOOK](PLAYBOOK.es.md) para construir desde cero · Otros experimentos del día en [EXPERIMENTOS.md](EXPERIMENTOS.md) (en portugués) · Más sobre el modelo en el [anuncio de OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/)
