---
source_handle: mac2-pilot-chen-moba-skill
fetched: 2026-12-20
source_url: https://arxiv.org/pdf/1702.06253
provenance: source-direct
substrate_confidence: source-direct
---
# Chen, Sun, Seif El-Nasr, Nguyen — Player Skill Decomposition in Multiplayer Online Battle Arenas (arXiv:1702.06253v1, 2017)

Read from extracted full text: abstract, introduction, notation, methodology (Steps 1-4), data description for League of Legends and Dota 2, Results and Discussion including Table 1, and the conclusion opening.

## Summary
Compares logistic-regression models of match outcome whose features are, respectively, a player base-skill weight per player, a base-skill weight per champion, both, and both plus a player-by-champion weight, on ranked League of Legends and Dota 2 matches, to see which skill components predict outcomes.

## Key passages
- Methodology (Step 2): seven hypotheses H1-H7 built from three components: player base skill, champion base skill, player-champion-specific skill. Team skill is the sum of the five members' skills; models use L2 regularisation chosen by 10-fold cross-validation (grid over 0.001-1000).
- Data (LoL): 972 seed players from the top two tiers, North America, 231,212 unique ranked matches in 2015, 93,098 players after including everyone in the crawled matches, 129 champions. Data (Dota 2): 3.5 million matches in 2015 filtered to ranked modes in North America with at least one player of public solo-queue MMR above 4000; 117,874 players plus "1 universal anonymous player", 111 champions, 195,538 matches. Players whose profiles are not public are treated as one anonymous player.
- Table 1 (test accuracy, mean +/- sd over 10 folds; LoL | Dota 2): player weights only 56.75% | 52.62%; champion weights only 55.62% | 59.16%; player + champion 58.82% | 59.53%; player + champion + player-champion 60.24% | 59.66%; TrueSkill 55.24% | 52.05%; majority-class baseline 53.22% | 52.65%.
- Reading (Results): in LoL player base skill, champion base skill and player-champion skill all add predictive accuracy; in Dota 2 "only the base skills of champions is the main source", player-champion specific skill adds a non-significant 0.13 points.
- Discussion: three suspected reasons for the divergence — better matchmaking in Dota 2, different game design (champion weights give more than 4 points higher accuracy in Dota 2 than in LoL), and the anonymity of many Dota 2 players.
- Anonymity check (Discussion): marking the same proportion of LoL players as anonymous still left a significant improvement from adding player skills, "but... the means of test accuracy decrease due to the loss of information."
- Setup note: every player starts each match from scratch in the model; the data are public match records with player IDs, champion IDs and outcome.
