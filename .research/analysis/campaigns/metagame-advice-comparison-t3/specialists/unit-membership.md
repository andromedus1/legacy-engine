---
description: "Specialist brief for the facet unit-membership: how a unit label attached to a list of components (expert signature, supervised class, topic mixture, embedding grouping, cluster, consensus of several labellers, concept-first definition) is produced, how label error changes estimates built on the label, and what evidence of size exists. Read when comparing hard expert-anchored labels with probabilistic membership, a sensitivity check, or a different basis for drawing units."
type: brief
kind: research
content_type: specialist-brief
campaign: metagame-advice-comparison-t3
facet: unit-membership
provenance: agent-synthesis
updated: 2026-12-21
summary: "Describes label-error propagation and the alternatives to hard labels in their own vocabularies, with measured sizes from outside the game domain (classifier labels, latent classes, topic weights, crowd labels), the disconfirming cases, and the designs of measurements a data owner could run; no ranking, no recommendation."
---

# Unit membership (U1 baseline; U2, U3, U4, U5, U8, U9): how labels are made, how their error reaches estimates, and what is measured

Scope and posture. This brief covers how a unit label is assigned to an artifact built from components, and what is known about the effect of getting that label wrong on estimates computed per unit. It records what each source says and measured, on what data, at what level of evidence. It does not rank and does not say what an adopter should do. Claims without a marker are carried by the cited attestation; `extends` marks my step beyond a source; `{inferred: ...}` marks composition across attestations.

Reading depth, in one place. Twelve new sources were attested for this brief (cited below as `mac3-memb-*`; the practitioner essay was read only as a tool-processed extract). Eleven were read at full-text depth for the sections named in each attestation; appendices and supplements were generally not read. Entries U5 (embeddings) and U9 (concept first) received no new full-text source; they rest on earlier attestations at search-summary or snippet depth. No source I read estimates win rates, matchup tables or ratings from sparse tournament records under label error; every size below comes from another domain and the transfer is `extends`.

## 1. Findings by family, in each family's own terms

### U1 (baseline): expert signature taxonomy

Native description. People name groups by recognised core components; statistical studies of artifacts often use such labels as the reference to validate against rather than as the object studied. In the sources already in the record, a topic-model blog checked 44 of 74 data-found groups against a community site's archetype list and found that 36 matched, the other 8 appearing to mix existing archetypes {confidence: search-summary} [msa-units-pfr974-lda]{501}; a fuzzy-multiset clustering paper reports clusters "of similar quality" to a hand-labelled expert dataset {confidence: search-summary} [msa-units-dockhorn-fuzzy-multiset]{502}. A practitioner essay argues that fixed archetype labels overstate diversity (two named archetypes "share 48/75 (64%) cards") and hide differences between versions of one archetype, and proposes working from full lists; it offers no measurement of how large any distortion is {confidence: search-summary} [mac3-memb-thoughtscour-archetypes]{3012}.

What the label carries. A hard label is a deterministic function from list to unit. Whether it is "error" depends on the estimand: the label can be wrong about the intended group (misclassification) or right about the group but too coarse for the question (grain, covered by another facet). The literature below speaks only to the first.

### Misclassification of a categorical covariate or label (measurement-error and generated-variable literature)

This literature is not a map entry; it is the part of the carried question that has measured sizes, so it is placed first. {inferred: it applies to unit labels because a unit label is a categorical variable measured by a classifier or a person; the sources study other variables.}

Native description. Four vocabularies describe the same object: misclassification of a categorical covariate with a misclassification matrix and a validation or surrogate sample [mac3-memb-hahn-xia-mixture]{3004}; surrogate labels with a gold-standard subsample drawn with known probability, used as the outcome of a regression [mac3-memb-egami-dsl]{3001}, and the same idea for regression coefficients and means with a "rectifier" [mac3-memb-angelopoulos-ppi]{3009}; automated-classifier misclassification as an independent or dependent variable, with four correction methods [mac3-memb-teblunthuis-misclass]{3002}; and "generated regressors" where an estimated label, topic weight or index enters a second-stage regression [mac3-memb-battaglia-generated]{3003}.

Measured sizes, each with its conditions:

- Outcome-label surrogate, simulation: "even with surrogate accuracy of 90%, the bias is substantial and the coverage of a 95% confidence interval is only 40% in downstream regression"; the data-generating process is described in a supplement I did not read [mac3-memb-egami-dsl]{3001}. In a 10,000-document benchmark with a language-model surrogate (accuracy 68% balanced, 90% imbalanced), surrogate-only regression failed on bias and coverage while gold-standard-only and the design-based estimator held nominal coverage [mac3-memb-egami-dsl]{3001}. On class-prevalence estimation with 100 gold labels, the surrogate-only estimate had coverage 0.0% on two binary tasks (accuracy 60.8% and 56.6%) and 67.2% on a six-category task at accuracy 70.3% [mac3-memb-egami-dsl]{3001}.
- Classifier as a covariate or outcome, real data: a toxicity classifier with accuracy 92% and F1 0.79 gave a different regression conclusion from manual labels, in one case a significant effect that manual labels did not show, because its errors correlated with identity disclosure (Pearson 0.121) [mac3-memb-teblunthuis-misclass]{3002}. In simulation of a misclassified binary independent variable with accuracy about 72%, the naive estimate was "severely biased" under non-differential error; under differential error (classifier output depends on the outcome, accuracy 74%) "the naive estimator is opposite in sign to the true parameter" [mac3-memb-teblunthuis-misclass]{3002}.
- Generated regressor, real data: a remote-work label from a classifier with 98-99% test accuracy, 16,315 postings; wage coefficient without controls 0.648 [0.600, 0.697] two-step, 1.052 [0.778, 1.327] bias-corrected, 0.563 [0.532, 0.595] joint; with occupation effects 0.364, 0.641, 0.448 [mac3-memb-battaglia-generated]{3003}. The authors' reading is that "what matters is not measurement error per se but its magnitude relative to sampling error", so large samples make small errors matter.
- Latent-class membership as exposure, simulation, 4 classes, n = 5,000, about 500 datasets per setting: at poor class separation (entropy about 0.70) the percent bias of a pure natural direct effect (true value 0.300) was 22.5% for modal class assignment and 29.9% for non-inclusive pseudo-class draws, against 3.5% for bias-adjusted three-step and 0.1% for the one-step model; coverage 80.9% and 84.9% against 95.3% and 95.8%. At good separation (entropy 0.90) modal assignment bias was 8.0% [mac3-memb-hammerton-latent-class]{3006}.
- Covariate misclassification, real data: adjusting a self-reported binary covariate (263 of about 440 positive) changed the effect on one outcome, with an estimated effect size around 2.6, "large impact", and for two other outcomes "does not result in a significant difference" [mac3-memb-hahn-xia-mixture]{3004}.

Direction. Misclassification does not always attenuate: bias toward the null is stated to hold for bivariate least squares with non-systematic error, with bias "away from 0" possible in models with more than one regressor or nonlinear models, and "systematic misclassification can bias inference in any direction" [mac3-memb-teblunthuis-misclass]{3002}; error may be "nonclassical" so that "there may be attenuation or amplification" [mac3-memb-battaglia-generated]{3003}.

### U2: supervised or probabilistic classification

Native description. Labelled examples give per-class component frequencies; a new list takes the most probable class. In the record: a Multinomial-Dirichlet classifier on labelled decks classified about 80% of a 300-deck test sample correctly at one smoothing value and 1 of 300 with none; closely related archetypes were confused; decks given at least 95% posterior were correct about 81% of the time {confidence: search-summary} [msa-units-tierney-bayes]{500}. The classifier produces a probability, which the other measured sources show is consumed in three ways: take the most probable class (modal assignment), draw the class at random from it repeatedly (pseudo-class draws), or keep it as a weight [mac3-memb-hammerton-latent-class]{3006}.

Evidence level. Demonstrated for classification accuracy on decks (one blog, one format) {confidence: search-summary}; independently measured, outside the domain, for the downstream effect of the class assignment rule [mac3-memb-hammerton-latent-class]{3006}.

### U4: topic models, mixed membership

Native description. A list is a mixture of latent groups, each a distribution over components; a list can belong to several groups. Used on Legacy lists with 74 topics chosen by a coherence score, topics unnamed until a person labels them {confidence: search-summary} [msa-units-pfr974-lda]{501}; used on a mobile card game starting at 5 topics and increasing while results stayed interpretable {confidence: snippet} [msa-units-dena-lda]{515}.

How error reaches estimates. When the topic weight is a covariate, the weight is estimated with error that is "proportional to C_i^-1", the number of observations in the list or document, and the bias in the second-stage coefficient grows with that error relative to sampling error: in a 916-CEO application with two topics the full-sample estimates were 0.405 two-step, 0.474 bias-corrected, 0.402 joint, "neither ... shifts the estimated effect size by a large amount"; with 10% of each CEO's time responses the two-step estimate became 0.227 [-0.038, 0.492] (insignificant) while bias correction gave 1.054 [0.789, 1.319] [mac3-memb-battaglia-generated]{3003}.

Stability of the fit itself. Reordering the training data changed the topics: 25 of 40 topics scored as unstable (overlap of 55% or less on the top 9 words) in one reported pair of runs on question-and-answer text [mac3-memb-agrawal-lda-order]{3010}. On synthetic corpora with known topics (50 corpora of 1,000 documents, 1,000 terms, 10 topics, each fitted 50 times), "LDA generally returned topics that were more similar across repeated fits than they were to the true generating topics" [mac3-memb-magsarjav-lda-recovery]{3011}: repeatability does not show recovery.

Evidence level. Demonstrated on game lists (blogs) {confidence: search-summary}; independently measured outside the domain for the generated-covariate effect and for instability.

### U5: embeddings and similarity

No new source was read. The map's sources address card and deck-building tasks, not strategy grouping; the use here is `extends` (map). I found no source measuring the effect of an embedding-defined grouping on a downstream rate estimate. Depth: not re-engaged beyond the map.

### U3: unsupervised clustering as the primary unit definition

Native description. A distance between component multisets, then groups, reviewed by an expert {confidence: search-summary} [msa-units-dockhorn-fuzzy-multiset]{502}. Stability of a data-found group is assessed by resampling and Jaccard matching: a mean Jaccard of at least 0.75 suggests a valid stable cluster, 0.6-0.75 "pattern but doubtful membership", below 0.6 not trusted, and "clusters obtained by very inflexible clustering methods may be stable but not valid" {confidence: search-summary} [msa-units-hennig-clusterboot]{509}.

How error reaches estimates, and a different kind of error. Groups defined by clustering the data and then compared on the same data produce selection error rather than label error: testing a difference between two estimated clusters with a classical test "yields an extremely inflated type I error rate", "even if two separate and independent data sets are used to define the groups and to test" [mac3-memb-gao-selective-clustering]{3007}; in a penguin example the classical p-values were small "even when testing for a difference in means between a single species", that is, between two pieces of one real group [mac3-memb-gao-selective-clustering]{3007}. The corrected test conditions on the clustering event and "may lead to lower power"; its conditional power and recovery probability rise with the true distance between clusters (n = 30, three clusters, 10 features, distances 4 to 7) and differ by linkage [mac3-memb-gao-selective-clustering]{3007}. The setting is Gaussian continuous features with known variance; a difference in win rates between data-derived groups is `extends`.

A model-based form of U3 is the latent class model; its measured downstream effects are in the misclassification section above [mac3-memb-hammerton-latent-class]{3006}.

### U8: consensus labelling from disagreeing sources

Native description. Reconcile labels from several sources by plurality or by a model of each source's reliability. In the record: a plurality-vote tool labelled 81% of 8 million samples and cannot label those where fewer than two engines agree {confidence: snippet} [msa-units-avclass]{506}; on a ground-truth set that tool reached 46.78% accuracy and antivirus majority voting 62.10% {confidence: search-summary} [msa-units-motif]{504}; a model giving each source a confusion matrix reached 64.16% against 51.41% and 54.09% for the vote tool with defaults and with an update, about 18.6% of reports containing no detection with the true family name {confidence: search-summary} [msa-units-claravy]{505}.

Theory on when the model beats the vote. In a one-parameter-per-worker model, majority voting is consistent only if more than half of the workers are experts and behaves like a random guess when fewer than half are; the reliability-weighted estimator converges quickly in that setting; but when workers are expert on only one of two item types the weighted estimator "is inferior" and majority voting "quite robust" [mac3-memb-gao-zhou-dawid-skene]{3008}.

Evidence level. Independently measured in software security; theory for the comparison; no application to strategy labels.

### U9: concept separated from criteria

Define what a unit is first; treat similarity, results and expert labels as separate lines of evidence. The only source is a search description of a biology argument that separates conceptualisation from delimitation, so the family is advocated, with the transfer by analogy {confidence: snippet} [msa-units-dequeiroz-species]{511}. The practitioner essay above is a use of the same stance (work from the full list, not the label) {confidence: search-summary} [mac3-memb-thoughtscour-archetypes]{3012}.

## 2. Corrections that use label uncertainty: what they need

- Validation or audit sample with known sampling probability, then a bias-corrected estimator: needs the gold-standard sample probability "known and bounded away from zero", and the surrogate need not be accurate for validity, only for efficiency [mac3-memb-egami-dsl]{3001}. Outcome labels only; the paper lists text as a predictor as outside its setting [mac3-memb-egami-dsl]{3001}.
- Prediction-powered intervals: need labelled and unlabelled samples from one distribution and a prediction rule independent of the labelled data; they are tighter than classical only when predictions explain outcome variance, with the model error below 25% at outcome rate 0.5 and "about 9.5%" at 0.1 for a binary mean with symmetric error [mac3-memb-angelopoulos-ppi]{3009}.
- Likelihood adjustment with an error model: consistent in all four situations the authors test (IV or DV, random or systematic error) but "requires specifying a valid error model" [mac3-memb-teblunthuis-misclass]{3002}. Multiple imputation of the label: consistent for the independent variable under both error types in that study, inefficient there, and inconsistent for a dependent variable [mac3-memb-teblunthuis-misclass]{3002}. For a continuous mismeasured exposure with 500 subjects and 250 validated, multiple imputation and maximum likelihood had similar mean squared error in four of five settings and a 15% difference in the extreme fifth [mac3-memb-messer-natarajan-mi]{3005}.
- Mixture representation with no validation data: identifiable when component densities are identifiable, error is non-differential and not systematic [mac3-memb-hahn-xia-mixture]{3004}.
- Bias-adjusted three-step and one-step latent class models, pseudo-class draws that condition on the analysis variables: bias small across all three class-separation levels in one simulation; pseudo-class draws that do not condition on the analysis variables were more biased than modal assignment in the tables read (29.9% against 22.5% for one effect, 21.0% against 13.1% for another, at poor separation) [mac3-memb-hammerton-latent-class]{3006}.
- Generated-regressor bias correction without validation data: needs an estimate of the expected false-positive rate or a topic-model structure, and relies on measurement error and sampling uncertainty being of comparable size [mac3-memb-battaglia-generated]{3003}.

## 3. Evidence by level, per family

| Family | Designed or advocated | Documented | Demonstrated | Independently measured |
|---|---|---|---|---|
| U1 expert taxonomy | practitioner essay arguing for lists over labels [mac3-memb-thoughtscour-archetypes]{3012} | used as validation reference in blogs and a clustering paper [msa-units-pfr974-lda]{501}[msa-units-dockhorn-fuzzy-multiset]{502} | none on estimate effect | none found |
| U2 classification | correction designs [mac3-memb-egami-dsl]{3001}[mac3-memb-angelopoulos-ppi]{3009} | one blog classifier [msa-units-tierney-bayes]{500} | assignment-rule effects in simulation [mac3-memb-hammerton-latent-class]{3006}; classifier-covariate effects on real data [mac3-memb-teblunthuis-misclass]{3002}[mac3-memb-battaglia-generated]{3003} | not on strategy data |
| U4 topics | none cited | blogs on game lists [msa-units-pfr974-lda]{501} | generated-covariate effect on real data [mac3-memb-battaglia-generated]{3003} | instability, recovery on synthetic corpora [mac3-memb-agrawal-lda-order]{3010}[mac3-memb-magsarjav-lda-recovery]{3011} |
| U5 embeddings | map only | map only | none read | none found |
| U3 clustering | stability rules of thumb [msa-units-hennig-clusterboot]{509} | game clustering papers [msa-units-dockhorn-fuzzy-multiset]{502} | post-clustering test with simulation [mac3-memb-gao-selective-clustering]{3007} | none on strategy data |
| U8 consensus | model of source reliability | tools [msa-units-claravy]{505} | theory comparison [mac3-memb-gao-zhou-dawid-skene]{3008} | ground-truth benchmark [msa-units-motif]{504} (software security) |
| U9 concept first | species-concept argument [msa-units-dequeiroz-species]{511} | none | none | none |

## 4. How an error or a choice here changes downstream strength estimates and the choice of strategy

What the sources measure is bias and coverage of a regression coefficient or effect, not rankings or choices. The path to strategy is composition {inferred: from the measured bias sizes plus the structure of a paired comparison}.

- Contamination identity {inferred: arithmetic, `extends`}. If mislabelled lists are a fraction e_A of what is called A and e_B of what is called B, and mislabelling is unrelated to results, the observed gap between the two units' win rates is (1 - e_A - e_B) times the true gap. Contamination moves each unit's rate toward the units it is confused with, so a pairing's estimate also borrows from the confusable units' other opponents. If mislabelling is related to results (a classifier that sends result-dependent lists to one label), the sources show the direction can reverse [mac3-memb-teblunthuis-misclass]{3002}.
- Weighted aggregates {inferred: `extends`}. A unit's expected performance against a field weights its pairings by field shares; label error on the opponent side changes both the cells and the weights, a second route for the same error.
- Size depends on class separation and sample size, not on accuracy alone: modal assignment bias of 8.0%, 14.8% and 22.5% at entropy 0.90, 0.80 and 0.70 for one effect [mac3-memb-hammerton-latent-class]{3006}; a classifier with 98-99% test accuracy still gave bias-corrected coefficients about 1.6 and 1.8 times the two-step ones (1.052 against 0.648; 0.641 against 0.364) at 16,315 observations, while the joint estimates were 0.563 and 0.448 [mac3-memb-battaglia-generated]{3003}; and a 10% subsample of responses turned a full-sample 0.405 into an insignificant 0.227 [mac3-memb-battaglia-generated]{3003}. At low counts per pair, sampling error is large relative to measurement error and the same sources imply the correction matters less {inferred: from the stated ratio of measurement to sampling error}.
- Whether a choice (the highest-ranked unit, a worst-case pairing) changes is not measured anywhere I read. Rank and decision stability under label perturbation is the open item (Section 8).

## 5. Disconfirming cases

- Corrections that added nothing or lost: for two of three outcomes, adjusting for misclassification "does not result in a significant difference" [mac3-memb-hahn-xia-mixture]{3004}; with all time responses, bias correction and joint estimation moved a topic-weight coefficient from 0.405 to 0.474 and 0.402, and the authors state bias "is not an inevitable part of using AI/ML-generated variables" [mac3-memb-battaglia-generated]{3003}; a prediction-powered analysis with a linear model needed n = 40 labelled points where the classical analysis needed 35 [mac3-memb-angelopoulos-ppi]{3009}; in a continuous-exposure comparison, multiple imputation and maximum likelihood had similar mean squared error in four of five settings [mac3-memb-messer-natarajan-mi]{3005}; one-step and bias-adjusted three-step estimates had 0.1% and 3.5% bias at poor separation [mac3-memb-hammerton-latent-class]{3006}.
- Cases where the cheaper analysis wins on error: "SL explicitly targets RMSE, it may be the better option if that is the primary consideration" [mac3-memb-egami-dsl]{3001}, and on a six-category task the surrogate-only estimate had lower RMSE (2.9) than gold-only (3.7) despite 67.2% coverage [mac3-memb-egami-dsl]{3001}; the feasible (manual-only) estimator "is less precise but consistent in all cases" [mac3-memb-teblunthuis-misclass]{3002}; a likelihood adjustment under systematic error "only does much better than the feasible estimator when the dataset is large" [mac3-memb-teblunthuis-misclass]{3002}.
- Finer or probabilistic units doing worse than a fixed grouping or hard cut: I found no report of this for game or tournament data. Outside it, a hierarchy-from-clustering study found its gain "does not arise from grouping together similar series but from the structure of the hierarchy" [msa-gap2-zhang-hierarchy-clustering]{908}. Simple vote beating a reliability model under misspecification is theory only [mac3-memb-gao-zhou-dawid-skene]{3008}.
- Data-derived groups can be repeatable and wrong: [mac3-memb-magsarjav-lda-recovery]{3011}; data-found groups can fail to reproduce under reordering [mac3-memb-agrawal-lda-order]{3010}.

## Disconfirming analysis

For each load-bearing claim I searched the attested sources for a counter-case. (a) "Label error biases downstream estimates materially": counter-cases exist and are listed above (Hahn-Xia two of three outcomes; Battaglia full-sample LDA); the supported form is conditional on error size relative to sampling error and on class separation, not general. (b) "Probabilistic or corrected handling beats modal assignment": the measured gap is in simulations at n = 5,000 with four classes [mac3-memb-hammerton-latent-class]{3006}; at good separation the bias of modal assignment is lower (8.0% against 22.5%), and one corrected variant (bias-adjusted three-step) was "slightly less efficient"; I found no study at counts near hundreds to low thousands of matches over 80 units. (c) "Reliability-weighted consensus beats plurality": measured in software-security labelling [msa-units-claravy]{505}; theory shows the reverse under misspecification [mac3-memb-gao-zhou-dawid-skene]{3008}. (d) "Data-defined groups are an alternative basis": the post-clustering inference result shows the groups' contrasts need a special test, and the stability sources show the groups can move [mac3-memb-gao-selective-clustering]{3007}[mac3-memb-agrawal-lda-order]{3010}.

## 6. Contradictions

Named positions side by side; no resolution.

- Multiple imputation of the label. TeBlunthuis et al.: consistent for an independent variable but "limited by its inefficiency", and inconsistent for a dependent variable, in simulations with classifier accuracy 72-74% and 1,000-10,000 observations [mac3-memb-teblunthuis-misclass]{3002}. Messer and Natarajan: multiple imputation and maximum likelihood "had similar MSEs" in the internal-validation design for four of five settings, with continuous mismeasured exposures and n = 500 [mac3-memb-messer-natarajan-mi]{3005}. {incommensurable: different variable types (categorical classifier output against continuous exposure), different implementations, different validation shares.}
- Pseudo-class draws. Hammerton et al.: non-inclusive draws had the largest bias (29.9% at poor separation) and inclusive draws were within 2.0%; the paper reports its findings for modal assignment and non-inclusive draws as "consistent with previous simulation studies (Bakk et al., 2013; Bray et al., 2015; Vermunt, 2010)", which I did not read [mac3-memb-hammerton-latent-class]{3006}. {ambiguous: what the earlier studies measured about draws that do or do not condition on the analysis variables; the primary papers were not fetched.}
- Plurality against source-reliability model. ClarAVy-type model beats plurality voting by about 4 to 5 points in an ablation on malware labels {confidence: search-summary} [msa-units-claravy]{505}; Gao and Zhou show majority voting is the more robust under a misspecified reliability model [mac3-memb-gao-zhou-dawid-skene]{3008}. {contested: field-level question of whether source errors in the labelling task are item-independent.}
- Sample splitting. Gao et al.: splitting data to cluster in one part and test in the other does not repair the post-clustering test [mac3-memb-gao-selective-clustering]{3007}; Egami et al. and Angelopoulos et al. use a held-out gold-standard sample to correct estimates [mac3-memb-egami-dsl]{3001}[mac3-memb-angelopoulos-ppi]{3009}. {incommensurable: the first is about testing groups defined by the data; the second about estimating a quantity of fixed, externally defined labels.}
- Whether the problem is bias or variance. Battaglia et al.: "the primary issue is bias, not incorrect standard errors" in their asymptotic framework [mac3-memb-battaglia-generated]{3003}; Hammerton et al. report over-precise and under-covering modal assignment, a variance problem as well [mac3-memb-hammerton-latent-class]{3006}. {tension: different estimands and asymptotic regimes.}
- Value of the measurement of accuracy. In one review of 48 studies using automated classifiers, 85% reported metrics such as recall or precision and one reported using an error correction [mac3-memb-teblunthuis-misclass]{3002}, while Hammerton et al. index the problem by class separation (entropy) [mac3-memb-hammerton-latent-class]{3006}; not opposed, but different handles. {inferred: complementary.}

## 7. Decision relevance (non-recommending)

Decision D5, three options as the packet states them: (A) keep hard expert-anchored labels as drawn; (B) add label uncertainty or a sensitivity check; (C) change how units are drawn.

What would have to hold for (B) to be warranted. The measured bias in the sources is large where classifier errors are systematic or class separation is poor and where samples are large relative to measurement error [mac3-memb-hammerton-latent-class]{3006}[mac3-memb-battaglia-generated]{3003}; it is small where measurement error is small relative to sampling error [mac3-memb-battaglia-generated]{3003}[mac3-memb-hahn-xia-mixture]{3004}. So (B) is supported on a data owner's records if (i) the label has non-trivial disagreement under a second labeller or an audit sample, (ii) the disagreement is concentrated on pairs of units whose win rates differ, (iii) it is related to results (non-systematic error would shrink gaps by the contamination identity; systematic error can flip them), and (iv) the estimate or the call moves under perturbation by more than its stated uncertainty. A sensitivity check rather than a correction is workable without gold labels (perturb labels from a plausible confusion matrix); a correction (error model, imputation, design-based) needs an audit sample, or the structural assumptions of the mixture or false-positive-rate approaches [mac3-memb-battaglia-generated]{3003}[mac3-memb-hahn-xia-mixture]{3004}.

What would have to hold for (C) (units drawn differently: probabilistic membership, unit defined relative to the decision, grouping by behaviour, lineage). The sources that measure alternatives to hard assignment are about outcomes of other variables, not about win rates. For membership as a probability, the evidence is that carrying the uncertainty (one-step, bias-adjusted three-step, conditional draws) removes most of the assignment-rule bias in simulation at n = 5,000 [mac3-memb-hammerton-latent-class]{3006}; whether that carries to units compared in sparse pairings at hundreds to low thousands of matches is unmeasured. For data-defined groups, selective-inference and stability results say the groups' contrasts need their own validity checks [mac3-memb-gao-selective-clustering]{3007}[msa-units-hennig-clusterboot]{509}. Alternatives that need data the public record may lack: a second labeller or audit sample; list-level component counts beyond a name; outcomes tied to lists rather than labels.

What retaining hard labels (A) would need: that labelling error be small (agreement high), non-systematic with respect to results, and small relative to the sampling error in each cell, so that the contamination shrinkage stays within the stated intervals; and that a stated limit be reported with the estimates (the hard-label assumption), as the sources recommend reporting classifier error even where they find it insufficient [mac3-memb-teblunthuis-misclass]{3002}. Retention with a stated limit is consistent with the cases where adjustment changed nothing [mac3-memb-hahn-xia-mixture]{3004}[mac3-memb-battaglia-generated]{3003}.

Next evidence that would settle it: the measurements in Section 8 on the data owner's own records; no further literature is expected to settle the size, because the sources do not include any measured on rankings or choices.

## 8. Decisive measurements (designs only, non-recommending)

1. Agreement and confusion. Draw a random audit sample of lists stratified by assigned label; obtain an independent second label (a person or a fixed alternative rule); estimate the confusion matrix with intervals. The sample size is set by the precision wanted per confusion cell; that is an open question for human estimation. Report the cells where confusion concentrates.
2. Systematic-error test. On the audit sample, test whether the label error is related to results (whether disagreement between labels depends on wins and losses given the true unit), the check TeBlunthuis et al. recommend before choosing a correction [mac3-memb-teblunthuis-misclass]{3002}.
3. Perturb and recompute. Replace each label by a draw from the estimated confusion matrix, repeated many times; recompute pair estimates, the unit-level summaries, and the two rules' calls; report the share of calls that change, rank agreement, and change in interval widths. This is a multiple-imputation-of-labels sensitivity analysis in the sense of Section 2 {inferred}.
4. Soft assignment. Recompute with each list contributing to each unit in proportion to an assignment probability; compare with step 3 and the hard-label baseline.
5. Alternative groupings from this facet. Recompute under the data-found groups (topic or cluster) and under the consensus of two labellers; run the repeat-fit stability check (different seeds and reordered input) on any data-found grouping [mac3-memb-agrawal-lda-order]{3010}[mac3-memb-magsarjav-lda-recovery]{3011}.
6. Calibration against sampling noise. Compare the shift from steps 3 to 5 with the sampling interval of each estimate; the sources suggest the ratio of the two decides whether the correction matters [mac3-memb-battaglia-generated]{3003}.

## 9. Vocabulary differences

- Misclassification, surrogate, validation sample (epidemiology and statistics) [mac3-memb-hahn-xia-mixture]{3004}; surrogate label, gold-standard sample, design-based sampling (computational social science) [mac3-memb-egami-dsl]{3001}; generated regressor, two-step, plug-in (econometrics) [mac3-memb-battaglia-generated]{3003}; automated classifier, error correction (communication science) [mac3-memb-teblunthuis-misclass]{3002}; rectifier, imputation against classical (prediction-powered inference) [mac3-memb-angelopoulos-ppi]{3009}.
- Latent class, entropy (class separation), classify-analyze, modal assignment, bias-adjusted three-step, pseudo-class draws, one-step [mac3-memb-hammerton-latent-class]{3006}.
- Truth inference from worker labels, one-coin model, spammer (crowdsourcing) [mac3-memb-gao-zhou-dawid-skene]{3008}; consensus labelling, open label set (malware) {confidence: search-summary} [msa-units-motif]{504}.
- Selective type I error, post-selection inference, double use of data [mac3-memb-gao-selective-clustering]{3007}.
- Topic stability, repeatability against recovery [mac3-memb-magsarjav-lda-recovery]{3011}; order effects [mac3-memb-agrawal-lda-order]{3010}.
- Species concept against delimitation {confidence: snippet} [msa-units-dequeiroz-species]{511}; archetype, deck core, version (card-game practice) [mac3-memb-thoughtscour-archetypes]{3012}.
- "Accuracy" in the classifier literature is a rate of correct labels; "entropy" in the latent class literature is a separation index; the two are not interchangeable handles for error size.

## 10. Categories possibly absent from the map

- Measurement-error correction for a categorical label (regression calibration, likelihood adjustment, multiple imputation of the true label, SIMEX named but not read) as a family of its own; the map has U2 and U8 but no entry for what happens to a downstream estimate [mac3-memb-teblunthuis-misclass]{3002}.
- Audit-sample designs with known sampling probability and prediction-powered or design-based estimators [mac3-memb-egami-dsl]{3001}[mac3-memb-angelopoulos-ppi]{3009}.
- Post-clustering (selective) inference for contrasts between data-defined groups [mac3-memb-gao-selective-clustering]{3007}.
- One-step joint estimation of latent membership and outcome as opposed to a classify-then-analyse pipeline [mac3-memb-hammerton-latent-class]{3006}; joint estimation of latent variables and regression [mac3-memb-battaglia-generated]{3003}.
- Fit-to-fit reproducibility of data-found groups as its own concern [mac3-memb-magsarjav-lda-recovery]{3011}.
- Unplaced carried question: the effect of treating unclassifiable lists as a residual "other" group; no fetched source measures it.

## 11. Limits and depth of reading

- Full-text reads (sections named in each attestation): Egami, TeBlunthuis, Battaglia, Hahn-Xia, Messer-Natarajan, Hammerton, Gao-Bien-Witten, Gao-Zhou (Sections 1, 2, 4), Angelopoulos (introduction and appendix passages), Agrawal, Magsarjav (abstract, set-up, conclusion). Appendices and supplements were generally not read, including the supplement carrying the Egami simulation design and the simulations in TeBlunthuis Appendix H.
- The practitioner essay was read as an extract only.
- Numeric sizes for TeBlunthuis simulations are in figures and are not recorded; only qualitative statements are cited.
- A search surfaced practitioner critiques of unclassified or "other" games and of archetype-level matrices; those pages were not fetched and nothing here relies on them.
- No source measures win-rate or ranking error under label error. All measured sizes come from regression coefficients, effects and prevalence in other fields, and the transfer to pair estimates is `extends` with the contamination identity as the bridge.
- Primary papers on pseudo-class draws and three-step latent class estimation (named in the Hammerton paper) were not fetched (PMC pages returned a bot-check and Europe PMC an error); statements about them are cited through the Hammerton paper only.
- Several sources use one asymptotic regime (measurement error comparable to sampling error), which may differ from sparse head-to-head records.

## 12. Acquisition candidates

Blocking: none. No dependent claim above rests on an unfetched source; the claim about earlier pseudo-class findings is held as `{ambiguous}` and attributed only through its fetched citer.

Enriching (each named in a fetched source as the standard reference):
- Nylund-Gibson et al. 2019, comprehensive review of ways to relate latent classes to a distal outcome; named by [mac3-memb-hammerton-latent-class]{3006} ("For a recent, comprehensive review"). Class: ingestible. Web availability: not checked. Completes: the pseudo-class draw versus bias-adjusted three-step disagreement, and class-separation thresholds.
- Bray, Lanza and Tan 2015 and Vermunt 2010 (three-step estimation); named by [mac3-memb-hammerton-latent-class]{3006} as the origin of the inclusive-draw and bias-adjusted methods. Class: ingestible. Web availability: not checked (the PMC mirror tried returned a bot check). Completes: the ambiguity in Section 6 on earlier pseudo-class findings.
- Carroll et al., the measurement-error text cited as [12] for the likelihood adjustment, and Fong and Tyler 2021; named by [mac3-memb-teblunthuis-misclass]{3002} (Fong and Tyler also by [mac3-memb-egami-dsl]{3001}). Class: ingestible. Web availability: not checked. Completes: error-model specification and exclusion-restriction conditions for correcting a categorical label.
- Shieh 2009, Hubbard et al. 2016 and Chu, Gustafson and Le 2010; named by [mac3-memb-hahn-xia-mixture]{3004} for mixture and validation-data approaches. Class: ingestible. Web availability: not checked. Completes: the non-differential misclassification mixture family and known-matrix benchmarks.

## Revisit if

- A source is found that measures pair estimates, ratings or rankings under label perturbation on competitive game data (this would replace the contamination identity as the bridge).
- The data owner's audit shows near-perfect label agreement, or strongly result-related disagreement; either changes which of the cases above applies.
- Primary latent-class sources are fetched and resolve the pseudo-class ambiguity.
- The history facet's treatment of units whose identity changes across a boundary shows that label error and boundary error cannot be separated.

## Corrections

- 2026-12-22, after the adversarial read of the campaign synthesis: a quotation attributed to the classifier-misclassification source was not in its record and was replaced by what the record carries. A statement that one-step and adjusted three-step estimates were close "at all separations" was narrowed to poor separation, the only level the record gives. The synthesis `../parent.md` is the current statement.
