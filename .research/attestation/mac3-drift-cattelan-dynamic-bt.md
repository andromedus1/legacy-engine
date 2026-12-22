---
source_handle: mac3-drift-cattelan-dynamic-bt
fetched: 2026-12-21
source_url: https://wrap.warwick.ac.uk/54660/1/WRAP_Firth_Dynamic_Bradley_j.1467-9876.2012.01046.x.pdf
provenance: source-direct
substrate_confidence: source-direct
title: Cattelan, Varin, Firth, Dynamic Bradley-Terry modelling of sports tournaments (J. Royal Statistical Society C 62(1):135-150, 2013; open-access published version)
---

# Attestation: Cattelan, Varin, Firth — dynamic Bradley-Terry with exponentially weighted moving averages

## Summary

Read from the PDF text: summary, introduction, sections 2 to 5 (model, two applications, predictive comparison, conclusions); reference list not read. Team abilities follow exponentially weighted moving average (EWMA) processes driven by each team's previous results, with a separate process and smoothing parameter for home matches and for away (visitor) matches. Applied to the 2009-2010 NBA regular season and the 2008-2009 Italian Serie A season.

## Key passages

- Sec 3.1, eq (3)-(5): "We specify an evolution of team ability in home matches which depends only on past matches played at home, whereas the ability when playing away depends only on past matches played as visitors." The home ability follows a_h(t) = lambda1 mu_h(t) + (1 - lambda1) a_h(previous home match), with a second EWMA and smoothing parameter lambda2 for visiting ability. "In the limiting case lambda1 = 1, the home team's ability depends only on the previous home match ... if lambda1 = 0 the home ability is constant in time and equal for all teams".
- Sec 3.2: smoothing parameters chosen by maximum profile likelihood on the data; the authors note that EWMA smoothing parameters are "often" chosen otherwise, and follow "the recommendation to identify the smoothing parameters by using available observations".
- Sec 4.1 (NBA, 1230 matches): maximum likelihood at lambda1 = 0.043 and lambda2 = 0.025, "close to 0, thus supporting the effect also of remote match results on the estimation of the present ability"; the maximized profile log-likelihood is -752.22 against -830.56 at lambda1 = lambda2 = 0 (no evolution).
- Sec 4.1 fit: mean Brier score of the fitted model 0.424 (four parameters) against 0.379 for the unstructured model (31 parameters) on the matches used to fit.
- Sec 4.1 prediction: model fitted to the first 82 competition days, then refitted each day to predict the next day, 638 matches predicted; mean predictive Brier score 0.421 for the proposed model and 0.409 for "the unstructured model" (one ability parameter per team, static; the authors state it "fits one ability parameter for each team"); 0.497 for "the empirical proportions of wins and losses of the home team computed on the first half of the competition days" held fixed for all later forecasts. The authors' conclusion: "the model proposed is very competitive with the unstructured model from a predictive point of view."
- Sec 4.2 (Serie A, 380 matches): 198 matches predicted after fitting the first 37 days; mean rank probability scores "for the unstructured and the EWMA model are essentially equal: 0.450 and 0.451 respectively"; empirical home/draw/away proportions 0.468, "4% larger than the value for the EWMA model". The fitted model gave Internazionale and Juventus significantly different abilities where the unstructured model did not.
- Sec 5: "Hence, the teams in the league are not the same in different seasons" (promotion and relegation), so team-specific starting values were not used for football.
- The unstructured baseline is a static model refitted on all matches played so far, i.e. an expanding window, not a fixed-length window or hard cut. No such baseline appears.
