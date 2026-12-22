---
source_handle: mac3-bound-he-patch-hte
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/2110.14632
provenance: source-direct
substrate_confidence: source-direct
title: Heterogeneous Effects of Software Patches in a Multiplayer Online Battle Arena Game (He, Tran, Jiang, Burghardt, Ferrara, Zheleva, Lerman; arXiv 2110.14632)
---

# Attestation: He et al. — patches as treatments, win-rate effects beyond the changed element

## Summary

Read from PDF text: abstract, introduction, data description, Sections 4-5.1 (causal-tree estimation, champion win rates, Figures 1-2 text), conclusion and limitations. Sections 5.2 onward (individual player effects) read only through the conclusion. Treats matches before a patch as control and matches after as treated, estimates heterogeneous effects on win probability with causal trees.

## Key passages

- Data (Sec 3): a League of Legends dataset collected "from mid-2014 to the end of 2016", described as "1.2 million unique players in 437 thousand matches" (as printed); ranked 5-versus-5 matches used for team win rate.
- Sec 1-4: treatment is "the patch of interest"; the paper says the specification of treatment is "typically biased, either through confounding or selection bias" and that the as-if-random assumption "we cannot guarantee"; the conclusion notes players change behaviour after patches.
- Sec 5.1.1: champion win rates vary by patch; Lucian's buff in 4.12 raises his win rate; Lucian's and Vayne's win rates across patches are negatively correlated (r = -0.46, p = 0.0002) because they play the same lane, so "even a change in a patch not related to Lucian can affect the final performance".
- Sec 5.1.2: in patch 4.12 the buffed champion's presence is the first causal-tree split; win rate rises by 5% for games with the buffed champion; with one teammate champion present the win rate "increases by 18%" and with another it "decreases by 12.6%" (p = 0.11, not significant); an unchanged champion's win rate rises by 23% when paired with the buffed champion and without a second champion, against a non-significant 4.2% without conditioning (p = 0.10).
- Conclusion: "changes to champions have an impact on all champions selected by the team, and not just the ones that were changed. Significant changes are generally identified as important splits in the causal tree, while small changes are ignored or shown in lower-level nodes." Limitation: results are observational; future work "should create controlled experiments".

## Notes

Pre/post windows around each patch are not stated in the parts read; sample sizes at tree leaves are shown only in figures.
