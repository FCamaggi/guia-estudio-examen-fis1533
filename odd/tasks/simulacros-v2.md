# Simulacros v2: 10 simulacros formato 2026-2 versionados de problemas reales

Objetivo: 10 simulacros nuevos (S3–S12) con el formato oficial 2026-2 (P1 o P2 a elección + P3 y P4 obligatorias, 18 pts, 150 min), versionados de problemas que ya salieron, y retirar los simuladores interactivos. Rama: `main` (repo sin rama de feature; commit solo con confirmación). Runner: G3 independiente (SymPy), `$` balanceados, `build.py`, `ui_check.cjs`, `nav_check.cjs`.

## Specs

- S1 (usuario, literal): "Quiero producir mas versiones de examenes, mas simulacros de examenes, desde ahora solo hare de estos simulacros"
- S2 (usuario, literal): "los simuladores interactivos no me sirven de nada, sacalos"
- S3 (usuario, literal): "quiero al menos 10, que tengan sentido en base a lo que va a entrar, una ejercicios como los que ya han salido, si quieres versionarlos marca que estan versionados del original, pero prioriza que se parezcan o evaluen lo mismo"
- S4 (usuario, literal): "quiero aumentar la probabilidad de hacer un simulacro que salga en el examen una pregunta parecida, similar o igual"
- S5 (usuario, literal): "extra: nuevo documento de recurso Ayudanti%CC%81as___Electricidad_y_Magnetismo___2026_2.pdf" → Ayudantía 29 (Repaso Examen; Prof. Rodrigo López; ayudantes Javiera Villalobos y Tomás Ávila): P1 arco λ0 cosθ, P2 conductor hueco + q + dieléctrico, P3 RC 90 %, P4 Kirchhoff dos fuentes, P5 [Examen 2025-2] espira que cae en B(z), P6 LC.
- S6 (hecho, `Electro/2026-2/Informacion-examen.md`): 4 preguntas, se responden 3; P3 y P4 obligatorias; P1 (I1) o P2 (I2) a elección.
- S7 (supuesto, banco §5.3–5.5): el precedente 2026-1 copió casi literal el P1 de cada interrogación; P3/P4 = Faraday-Lenz y RL/RLC en tiempo y frecuencia (Carlos). Cada problema de la I1 y la I2 2026-2 aparece dos veces (una casi literal + inciso nuevo, otra versionada).

## Tasks

| ID | S# | Ruta | Estado |
|---|---|---|---|
| T1 | S1,S3,S4,S5,S7 | delegado: 10 writers en paralelo (Writer trigger a: 10 unidades independientes, superficies disjuntas, cientos de líneas cada una) | hecho (S3–S12 creados; S9 completado tras corte de cuota) |
| T2 | S3 | delegado: verificadores G3 independientes | hecho (SymPy/cálculos verificados en S3–S12; auditoría estructural y MathJax sin errores) |
| T3 | S2 | inline: quitar t01, `js/07-simuladores.js`, CSS y checks asociados | hecho (t01, js, reglas `.sim`/`.seg` y `#t01` en CSS, nav/ui check) |
| T4 | S1,S6 | inline: manifest, bloque E, R01 (plan de uso), README, build, ui/nav check | hecho (`manifest.json`, `r01-simulacros`, `css/main.css`, `build.py` 24/24, `nav_check`/`ui_check` en `index.html` y `dist/guia-examen.html`) |

### Matriz de simulacros (fuente de cada problema)

| Sim | P1 (I1) | P2 (I2) | P3 Faraday-Lenz | P4 RL/RLC/CA |
|---|---|---|---|---|
| S3 | I1 2026-2 P1 casi literal + inciso nuevo | I2 2026-2 P2 casi literal + inciso nuevo | Examen 2026-1 P2 | Examen 2026-1 P3 |
| S4 | I1 2026-2 P2 casi literal + inciso nuevo | I2 2026-2 P3 casi literal + inciso nuevo | Espira cuadrada frente a alambre (Carlos; 2024-1 P2, 2025-1 P4) | RLC serie EDO + CA (Carlos; Examen 2025-2 P3) |
| S5 | I1 2026-2 P3 casi literal + inciso nuevo | I2 2026-2 P1 casi literal + inciso nuevo | Examen 2025-2 P2 = Ay29 P5 | Ay26 P2 + Ay26 P3 |
| S6 | Ay29 P2 | Examen 2026-1 P1B | Ay28 P1 | Ay28 P4 |
| S7 | Ay29 P1 | Ay29 P4 + Ay29 P3 | Ay27 P1 | Ay28 P3 + RL |
| S8 | Examen 2025-2 P1 (dieléctricos serie/paralelo, Carlos) | Examen 2024-2 P2 | Ay26 P1 / Examen 2024-2 P1 | Examen 2024-2 P3 |
| S9 | Examen 2026-1 P1A | I2 2026-2 P2 versionado | Ay28 P2 + campo E inducido | Examen 2025-1 P5 |
| S10 | I1 2026-2 P1 versionado | I2 2026-2 P3 versionado | Barra en rieles: fem de movimiento y potencia | Ay27 P2 + RL |
| S11 | I1 2026-2 P3 versionado (capas serie/paralelo) | I2 2026-2 P1 versionado | Alambre con I(t) + espira fija, M (Carlos "J variable") | Ay29 P6 + CA mixta |
| S12 | I1 2026-2 P2 versionado + dipolo/torque | Repaso I2 otra sección (Ay18/19) | Espira coaxial con fuente móvil (2024-2 P4 / 2023-1 P3) | Examen 2023-2 Ej 1 (RL/LC + energía) |

## Log

- L1 (2026-11-29): pedido original verbatim en S1–S5.
- L2: el MCP `antigravity-worker` no conectó (timeout); los writers van como subagentes nativos.
- L3 (2026-11-29): S9 completado tras límite de 5h, tabla `#r01-simulacros` y CSS del bloque E (`s01`–`s12`) agregados; `build.py` (24/24 unidades), auditoría estructural/MathJax (S3–S12 y R01), `nav_check.cjs` y `ui_check.cjs` en `index.html` y `dist/guia-examen.html` todos en PASS.
