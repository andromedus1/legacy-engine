---
source_handle: mac2-pilot-chessbase-best-by-test
fetched: 2026-12-20
source_url: https://en.chessbase.com/post/1-e4-best-by-test-part-2
provenance: source-direct
substrate_confidence: source-direct
---
# ChessBase — 1.e4 "Best by Test"? (Part 2): Controlling for the rating gap (practitioner article)

Read: the whole page as extracted HTML text (about 18,000 characters). Part 1 was not retrievable (404 at the tried address); its claims are known only through this article's restatement. An author's blog-style analysis, not peer reviewed.

## Summary
Tests whether White's higher average score after 1.d4 than after 1.e4 in master-level games is due to the move or to who plays it, by regressing White's score on the rating gap, the average rating, their product and the move.

## Key passages
- Problem statement: "we saw last time that White tends to play e4 when he is lower rated than Black and d4 when he is higher rated. Thus, it isn't clear if d4's higher percentage score comes from it being the better move or from White being the better player."
- Method: explain the percentage score by the rating gap, then "any remaining difference in percentage scores would be due to either e4 or d4 being the better move."
- Elo-colour adjustment (adding a few points to White) did not remove systematic bias; the author cites ChessTempo data in which White's performance edge, expressed as equivalent rating points when both players are rated at least 2200, 2300, 2400, 2500, 2600, 2700, is 38, 40, 42, 43, 46, 44 after 1.e4 and 38, 41, 44, 45, 44, 39 after 1.d4, concluding White's edge depends on both the rating gap and the average rating.
- Result: "the result from Part 1 is overturned: whether White played e4 or d4 is very much statistically significant (p-value = 0.0086) once these other factors are accounted for. However, the practical significance is not so great. The coefficient on the e4 variable is 0.002... you would score 2 more points" per 1,000 games.
- Robustness: leaving out the gap-by-average-rating term gives 0.20% instead of 0.22%; the e4 effect did not differ with gap or average rating; including transpositions (822,945 games) gives similar results.
- Sample (footnote): 673,041 games, both players above 2199, average rating below 2700, rating gap between -350 and 350; "A large number of models were tried, but only this one stood up to scrutiny."
