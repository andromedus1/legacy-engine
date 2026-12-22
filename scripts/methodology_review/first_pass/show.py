import json
r=json.load(open('/private/tmp/claude-501/s/372237379020/scratchpad/pkgA/sim.json'))
f=lambda x: 'na' if x is None else f'{x:.3f}'
for s in r['results']:
    print('\n##',s['scenario'],'perf rho',f(s['perf_rank_correlation']),{k:round(v,4) for k,v in s['realism'].items()})
    T=list(next(iter(s['floor'].values()))['targets'])
    for k,v in s['floor'].items():
        print(f"{k:44s} {v['selected_deck_median_matches']:5.0f} {f(v['share_selected_under_100_matches'])} {f(v['deciding_cell_has_no_matches'])} {f(v['optimism_vs_own_target'])} {v['eligible_decks']:3.0f} | "+' | '.join(f"{f(v['targets'][t]['mean_regret'])} {f(v['targets'][t]['selected_in_true_top8'])} {f(v['targets'][t]['rank_correlation'])}" for t in T))
    for k,v in s['performance'].items():
        print(f"  PERF {k:30s} optim {f(v['mean_optimism'])} {[round(x,3) for x in v['optimism_5_50_95']]} regret {f(v['mean_regret'])} best {f(v['selected_is_true_best'])} top8 {f(v['selected_in_true_top8'])} medN {v['selected_deck_median_matches']:.0f} <200 {f(v['share_selected_under_200_matches'])} cover {f(v['interval_covers_truth_for_selected'])} true {f(v['selected_true_performance'])}")
