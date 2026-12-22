---
source_handle: mac1-obs-kwakkel-scenario-discovery
fetched: 2026-12-20
source_url: https://strathprints.strath.ac.uk/70863/1/Kwakkel_Cunningham_TFSC2016_Improving_scenario_discovery_bagging_random_boxes.pdf
provenance: source-direct
substrate_confidence: source-direct
---
# Kwakkel & Cunningham 2016 — Improving scenario discovery by bagging random boxes (Technological Forecasting & Social Change 111:124-134)

Read: abstract and introduction (pp.124-125). The method description, the three case studies and the discussion were not read.

## Summary
Describes scenario discovery, in which a simulation model is run over many combinations of uncertain inputs and a rule-induction algorithm (PRIM) extracts boxes of input space that lead to outcomes of interest; proposes bagging to reduce hill-climbing defects.

## Key passages
- Definition (abstract): "Scenario discovery is a model-based approach to scenario development under deep uncertainty ... The most frequently used algorithm is the Patient Rule Induction Method (PRIM). This algorithm identifies regions in an uncertain model input space that are highly predictive of model outcomes that are of interest."
- Deep uncertainty (s1): "it is possible to enumerate the possibilities (e.g. sets of model inputs, alternative relationships inside a model), without ranking these possibilities in terms of perceived likelihood or assigning probabilities to them".
- Inputs required (s1): the approach works by "conducting a series of computational experiments" with a simulation model whose uncertain inputs are varied; the resulting data set is analysed to find regions "of interest".
- Reported decision use (s1): "Preliminary experiments with real world decision makers suggest that scenario discovery results are decision relevant and easier to interpret for decision makers than probabilistic ways of conveying the same information (Parker et al., 2015)."
- Set size and quality are analyst-judged (s1): the peeling trajectory shows how the number of uncertainties defining a box varies with density (precision) and coverage (recall), "This allows for making a judgment call by the analyst balancing interpretability, coverage, and density."
- Spurious-factor control (s1): Bryant and Lempert propose "a resampling procedure and a quasi-p-values test", the latter "essentially a one sided binomial test".
- Defects (s1): hill climbing "can only find a local optimum", can stall on plateaus, ridges and valleys; the improved version "is more robust to new data ... and is less prone to overfitting" (abstract).
