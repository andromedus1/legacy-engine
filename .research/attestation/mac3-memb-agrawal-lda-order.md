---
source_handle: mac3-memb-agrawal-lda-order
fetched: 2026-12-21
source_url: https://arxiv.org/pdf/1608.08176
provenance: source-direct
substrate_confidence: source-direct
title: What is Wrong with Topic Modeling? (and How to Fix it Using Search-based Software Engineering) (Agrawal, Fu, Menzies; arXiv 1608.08176)
---

# Attestation: Agrawal, Fu, Menzies — topic instability under data reordering, and a tuning remedy

## Summary

Read from the PDF text: abstract, introduction, the instability example (Section 2.2-2.3), the stability measure (Section 4.2). Results sections for the tuned method (LDADE) were not read; only the abstract's statements about them are recorded. Data: a programmer question-and-answer site, software-engineering paper titles and abstracts, and software defect reports. The topic words are text tokens; the application is to text, not to decks.

## Key passages

- Abstract: "LDA suffers from 'order effects', i.e., different topics are generated if the order of training data is shuffled. Such order effects introduce a systematic error for any study." Results: "(i) standard LDA exhibits very large topic instability; (ii) LDADE's tunings dramatically reduce cluster instability; (iii) LDADE also leads to improved performances for supervised as well as unsupervised learning." Conclusion: "using standard LDA with its 'off-the-shelf' settings should now be depreciated."
- Sec 2.2 (p3-4): "running LDA twice with different randomly generated input orderings (keeping all other parameter settings intact)" and scoring topics by word overlap: "25 of the 40 topics in that figure show instability (have an overlap of 55% or less)" using the top n = 9 words; "an analysis of n > 9 words per topics leads to near zero percent overlap of the topics generated in different runs (see Section 5.1)."
- Sec 4.2: stability is the median overlap of the top-n words of a topic across m runs, each run with a shuffled order and a different random seed; an example scores a topic as the fraction of runs that share n terms with it.
