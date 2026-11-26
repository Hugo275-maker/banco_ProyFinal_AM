# Plan de trabajo y reparto

**Caso:** Segmentación de clientes — Banca Personas del Banco Financiero.
**Base:** `BASE_SEGMENTACION` — 1,002 encuestas, 47 afirmaciones Likert 1–5.
**Flujo (el del profesor):** correlaciones → Bartlett/KMO → análisis factorial varimax → scores → k óptimo → K-means → perfilamiento → validación con LDA.

## Hugo — Coordinación, negocio e integración ✅ base lista

- [x] Repo, estructura, ramas, `src/config.py` común, README y guías
- [x] Base convertida a CSV y verificada (1,002 × 48, sin perdidos ni duplicados, rango 1–5)
- [x] Carátula y contexto del caso
- [x] 1. Objetivo de negocio (general, específicos y KPIs)
- [x] 2. Objetivos analíticos (técnica, entregable y responsable)
- [x] 3. Hipótesis H1–H6 con prueba y criterio de decisión
- [x] `00_Notebook_Final.ipynb` que integra las secciones de todos
- [ ] Fusionar las ramas del equipo y revisar que cada número del informe coincida con los notebooks
- [ ] Informe final (Word/PDF) y presentación
- [ ] (Opcional) App en Streamlit para clasificar un cliente nuevo

## Roger — 4. EDA → `01_EDA.ipynb` → `base_limpia.csv`

- Calidad: perdidos, rango 1–5, `Enc` duplicados, encuestados con varianza cero
- Estadísticos por ítem; top-2-box por ítem (barras ordenadas)
- Resumen por tema (`TEMAS`) y comentario de cada uno
- Heatmap de correlaciones y top 15 de pares más correlacionados
- Outliers multivariados (Mahalanobis)
- 5–8 hallazgos en lenguaje de negocio

## Deivis — 5.1 Análisis factorial → `02_Analisis_Factorial.ipynb` → `scores_factoriales.csv`

- Bartlett, KMO global y por ítem
- N.º de factores: Kaiser, scree plot, varianza acumulada, análisis paralelo (justificar; el profesor usó 13)
- Varimax, cargas > 0.4, comunalidades; nombre de cada factor
- Scores (regresión) + `cargas_factoriales.csv` + `nombres_factores.csv`
- Conclusión de H1
- Pasar a Ana una primera versión de los scores lo antes posible

## Ana — 5.2 Clusterización y validación → `03_Clustering.ipynb` → `base_segmentada.csv`

- Silueta, codo y gap (k = 2…15); K-means con `n_init=25`, `random_state=SEED`; k interpretable (≈4–7)
- Contraste con Ward o PAM (tabla cruzada)
- Tamaños, SCI/SCE/SCT, silueta por cluster, gráfico de clusters
- LDA: matriz de confusión y % de error (H2)
- Estabilidad con 3–5 semillas

## Miguel — 5.3 Perfilamiento, 6. Estrategias, 7. Conclusiones → `04_Perfilamiento.ipynb`

- Tamaños; medias y top-2-box por segmento; heatmap y radar
- ANOVA / Kruskal-Wallis (H2) y pruebas de H3–H6
- Nombre y ficha de cada segmento (comparar con los 6 perfiles del diccionario)
- Matriz de estrategias: producto, canal, mensaje, fidelización y prioridad
- Conclusiones, recomendaciones y limitaciones

## Orden

| Fase | Quién | Qué | Depende de |
|---|---|---|---|
| 1 | Roger, Deivis | EDA; Bartlett/KMO/n.º de factores con la base original | Repo listo ✅ |
| 2 | Deivis → Ana | Scores finales → clusters | Base limpia / scores |
| 3 | Miguel | Perfiles e hipótesis | `base_segmentada.csv` |
| 3 | Todos | Reunión para cerrar k y nombres de segmentos | Ana + Miguel |
| 4 | Miguel, Hugo | Estrategias, conclusiones, informe y presentación | Segmentos cerrados |

## Notas

- La segmentación es actitudinal: la base no trae edad, ingreso ni zona.
- La lámina 15 del PDF dice "Banco Pichincha": en todo el informe usamos **Banco Financiero**.
- Del script R del profesor no copiar `scores_final` (no existe; es `cbind(scores, Grupos)`) ni `kmeans(scores, 14)` sin semilla ni `nstart`.
