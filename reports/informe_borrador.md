# Informe — Proyecto Integrador (borrador)

> Texto del informe. Las secciones 1–3 están completas; el resto se llena con los resultados de cada notebook.

# UNIVERSIDAD ESAN
### Ingeniería de Tecnología de Información y Sistemas
### Análisis Multivariado I — Mg. Omar A. Chincaro Del C.

## PROYECTO INTEGRADOR
# Segmentación actitudinal de clientes de Banca Personas — Banco Financiero
### Modelo de clusterización (Análisis factorial + K-means)

**Integrantes**

| Integrante | Responsabilidad |
|---|---|
| Hugo Flores | Coordinación, objetivos, hipótesis e integración |
| Roger | Análisis exploratorio de datos (EDA) |
| Deivis Guivar | Análisis factorial |
| Ana | Clusterización y validación |
| Miguel | Perfilamiento, estrategias y conclusiones |

Lima, 2026-II


> Completar los apellidos de cada integrante antes de la entrega.

---

## Contexto del caso

El **Banco Financiero** tiene tres bancas: Banca Personas, Banca Microfinanzas y Banca Empresas.
**Banca Personas** atiende a **800,000 clientes** (personas naturales) en los negocios *Personas* y *Convenios*,
a través de **100 agencias** a nivel nacional, banca telefónica y banca digital.

Hoy la banca minorista **ofrece los mismos servicios financieros a todos sus clientes**. El área de Marketing identificó cuatro problemas:

| # | Problema de marketing | Consecuencia para el negocio |
|---|---|---|
| P1 | No se entienden las necesidades financieras de los clientes a partir de los datos | Oferta genérica, poco relevante para cada cliente |
| P2 | Baja venta de servicios financieros (*up-selling*) y venta cruzada (*cross-selling*) | Pocos productos por cliente y menor ingreso por cliente |
| P3 | Faltan estrategias de fidelización para retener a los clientes más rentables | Riesgo de fuga hacia la competencia |
| P4 | Falta de posicionamiento de la banca minorista | La marca no se diferencia en la mente del cliente |

Para atacarlos se realizó una **encuesta de actitudes financieras a 1,002 clientes**, con 47 afirmaciones
(`s1_1` … `s1_47`) en escala Likert de 1 (totalmente en desacuerdo) a 5 (totalmente de acuerdo), que cubren
canales digitales, tarjeta de crédito, préstamos, ahorro, uso de efectivo, comisiones, finanzas personales y la relación con el banco.

### Datos utilizados

| Elemento | Detalle |
|---|---|
| Unidad de análisis | Cliente de Banca Personas del Banco Financiero |
| Tamaño de muestra | 1,002 encuestas |
| Variables | 47 afirmaciones actitudinales (s1_1 … s1_47) |
| Escala | Likert 1 (totalmente en desacuerdo) a 5 (totalmente de acuerdo) |
| Valores perdidos | 0 |
| Fuente | BASE SEGMENTACIÓN.sav |

Agrupación temática de los ítems (detalle en `src/config.py`):

| Tema | N.º de ítems | % de acuerdo promedio (respuestas 4–5) |
|---|---|---|
| Relación con el banco | 5 | 73.9% |
| Comisiones y beneficios | 4 | 71.8% |
| Ahorro y seguridad | 3 | 67.2% |
| Préstamos y crédito | 9 | 56.7% |
| Uso de efectivo | 3 | 50.9% |
| Finanzas personales | 3 | 40.6% |
| Tarjeta de crédito | 10 | 36.9% |
| Canales digitales | 10 | 31.4% |

## 1. Objetivo de negocio

**Objetivo general**

Pasar de una oferta única a una **oferta diferenciada por segmento de cliente** en Banca Personas, para
**incrementar la venta cruzada y el up-selling, retener a los clientes de mayor valor y fortalecer el posicionamiento**
de la banca minorista del Banco Financiero.

**Objetivos específicos de negocio**

| # | Objetivo de negocio | Problema que ataca | Indicador (KPI) para medirlo |
|---|---|---|---|
| ON1 | Conocer qué tipos de cliente tiene el banco según sus actitudes y necesidades financieras | P1 | N.º de segmentos accionables identificados y descritos |
| ON2 | Diseñar ofertas de productos (TC, préstamos, ahorro, CTS, canales digitales) a la medida de cada segmento | P2 | Productos por cliente; tasa de conversión de campañas de cross/up-selling por segmento |
| ON3 | Definir acciones de fidelización para los segmentos de mayor potencial | P3 | Tasa de retención / deserción por segmento |
| ON4 | Construir una propuesta de valor y un mensaje de posicionamiento por segmento y por canal | P4 | Recordación y preferencia de marca; uso de canales digitales |

## 2. Objetivos analíticos

| # | Objetivo analítico | Técnica | Entregable | Responsable | Apoya a |
|---|---|---|---|---|---|
| OA1 | Describir la base: calidad de datos, distribución de respuestas, % de acuerdo por ítem y por tema, correlaciones | EDA: estadísticos, top-2-box, heatmap de correlaciones, Mahalanobis | `01_EDA.ipynb`, `base_limpia.csv` | Roger | ON1 |
| OA2 | Reducir las 47 actitudes a un número pequeño de dimensiones latentes interpretables | Bartlett, KMO, análisis factorial con rotación varimax, scores por regresión | `02_Analisis_Factorial.ipynb`, `scores_factoriales.csv` | Deivis | ON1 |
| OA3 | Agrupar a los clientes en segmentos homogéneos por dentro y distintos entre sí | K-means sobre los scores (silueta, codo, gap); contraste con Ward/PAM | `03_Clustering.ipynb`, `base_segmentada.csv` | Ana | ON1–ON4 |
| OA4 | Validar estadísticamente la segmentación | Análisis discriminante (LDA), matriz de confusión, silueta, estabilidad con varias semillas | `03_Clustering.ipynb` | Ana | ON1 |
| OA5 | Caracterizar y nombrar cada segmento y contrastar las hipótesis | Medias y top-2-box por segmento, ANOVA / Kruskal-Wallis, heatmap y radar | `04_Perfilamiento.ipynb`, `perfiles_segmentos.csv` | Miguel | ON2–ON4 |
| OA6 | Traducir los segmentos en estrategias comerciales | Matriz segmento × producto × canal × mensaje × fidelización | Secciones 6 y 7 | Miguel + equipo | ON2–ON4 |

## 3. Planteamiento de hipótesis

Las hipótesis se plantean antes del análisis y se contrastan en el perfilamiento (`04_Perfilamiento.ipynb`).
Para cada una se indica cómo se prueba y con qué criterio se acepta. Nivel de significancia: **α = 0.05**.

| H | Hipótesis (H₁) | Ítems / variables | Prueba | Criterio para aceptarla | Problema |
|---|---|---|---|---|---|
| **H1** | Las 47 actitudes financieras se resumen en un número reducido de factores latentes interpretables | `s1_1`…`s1_47` | Bartlett, KMO, autovalores > 1, scree plot, varianza acumulada | Bartlett p < 0.05; KMO ≥ 0.6; factores con interpretación clara | P1 |
| **H2** | Existen segmentos de clientes con actitudes financieras significativamente distintas | Scores factoriales × segmento | ANOVA (o Kruskal-Wallis) por factor; LDA | p < 0.05 en la mayoría de factores; error de clasificación del LDA ≤ 15% | P1 |
| **H3** | Existe un segmento con alta afinidad digital y otro que prefiere la agencia y el efectivo | Digitales: `s1_11`, `s1_17`, `s1_41`, `s1_42`, `s1_47`; tradicionales: `s1_24`, `s1_13` | Comparación de medias / top-2-box entre segmentos (ANOVA + post-hoc) | El factor digital difiere significativamente y con signo opuesto entre al menos dos segmentos | P2, P4 |
| **H4** | Al menos un segmento muestra una predisposición alta al crédito y a la tarjeta (oportunidad de cross/up-selling) | `s1_16`, `s1_18`, `s1_33`, `s1_36`, `s1_37`, `s1_46` | Top-2-box del segmento vs. total de la base (prueba de proporciones) | Top-2-box del segmento significativamente mayor al promedio total | P2 |
| **H5** | Existe un segmento con signos de presión financiera (no le alcanza el dinero, la TC le preocupa) que requiere un trato diferenciado | `s1_10`, `s1_15`, `s1_31`, `s1_39` | Comparación de medias entre segmentos | Al menos un segmento con media significativamente mayor al resto | P3 |
| **H6** | Operar sin comisiones y sentir que el banco se preocupa por el cliente son valorados por todos los segmentos (base común de la propuesta de valor) | `s1_22`, `s1_35`, `s1_38` | Top-2-box por segmento | Top-2-box ≥ 70% en todos los segmentos | P3, P4 |

> H1 la contrasta Deivis (análisis factorial); H2 la contrastan Ana (LDA) y Miguel (ANOVA); H3–H6 las contrasta Miguel.
> Los nombres de los factores pueden cambiar tras el análisis factorial: las hipótesis se evalúan sobre el factor que agrupe esos ítems.

## 4. Análisis exploratorio de datos (EDA)
*Responsable: Roger — pendiente.*

## 5. Solución analítica: clusterización
### 5.1 Análisis factorial
*Responsable: Deivis — pendiente.*
### 5.2 Clusterización y validación
*Responsable: Ana — pendiente.*
### 5.3 Perfilamiento de segmentos y contraste de hipótesis
*Responsable: Miguel — pendiente.*

## 6. Estrategias a partir de los datos y la solución analítica
*Responsable: Miguel + equipo — pendiente.*

## 7. Conclusiones y recomendaciones
*Responsable: Miguel + equipo — pendiente.*
