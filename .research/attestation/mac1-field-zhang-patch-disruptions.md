---
source_handle: mac1-field-zhang-patch-disruptions
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/2207.02736
provenance: source-direct
substrate_confidence: source-direct
---
# Zhang and Keegan (2022) — Characterizing disruptions in online gaming behavior following software patches (arXiv:2207.02736)

Read: abstract, introduction and background start, the method passages on daily pick vectors, cosine similarity and Gini (PDF pp.4-6), the results on cosine similarity and Gini (pp.12-15), the regression of behavioural change on patch severity, and the limitations discussion. The survey design and patch-note coding sections were read only in part.

## Summary
Measures, for eleven major patches of a multiplayer online game (patches 6.78 to 6.88), how the distribution of characters picked changes in the 30 days before and after a patch, using daily pick-count vectors, cosine similarity to the vector 30 days after the patch, and the Gini coefficient of pick concentration, and relates the size of the change to a "patch severity index" built from patch-note content and survey weights.

## Key passages
- Abstract: "We found that the severity of patches is correlated with the magnitude of behavioral changes following a patch." Data are described as "more than 53 million matches" over 30 months in the abstract and as "532 million matches" in the limitations section; the text also gives a 36-month period for the public dataset (internal inconsistency in the source).
- Design: "we condensed character selection behavior into daily aggregated frequency vectors for 30 days before and after each major patch ... to establish a baseline ... and then measure whether and how long it takes for character selection behavior to stabilize following the patch as players converge on new meta-strategies"; matrix M[i,j] = picks of character j on day i, i in [-30, 30], 102 characters.
- Cosine-similarity measure: each day's pick vector is compared with the vector 30 days after the patch; "Low similarity scores mean that players' character selection behavior was substantially different than 30 days after the patch."
- Survey: a large majority agreed with "If I am not sure a character is buffed or nerfed, I will want to try it in a game" (24.8% strongly and 37.1% somewhat agree in the quoted item) and "I experiment with different characters that are changed in this patch" (24.8% strongly, 53.1% somewhat).
- Non-patch disruptions: "There are some anomalies ... unrelated to patch-related behavioral changes", e.g. a server outage about 25 days after patch 6.79 and a major tournament 20 days before 6.82; "These anomalies follow a similar shape as patch-induced disruptions and suggest that patches are not the only mechanism that disrupt players' character selection behavior."
- Severity relationship (Fig. 11 text): change in cosine similarity from the day before the patch to 30 days after is positively related to the severity index (beta = 0.17, p = 0.083, r = 0.54); change from the day after the patch to 30 days after: beta = 0.12, p = 0.393, r = 0.29; Gini changes beta = 0.09, p about 0.36-0.37, r about 0.30. Patch 6.87 is "a major outlier from the trend". Eleven data points; most relationships are not significant at the 5% level.
- Limitations: "our primary unit of analysis were the 11 major patches"; patches introduce many changes at once so "it is very difficult to causally isolate the relationship between the types of changes and the magnitude of behavior changes"; results "should only be interpreted in the context of this large-scale sample ... for Dota 2 within this specific time frame."
- The paper describes behaviour change in aggregate pick shares; it does not report a forecasting model of post-patch shares.
