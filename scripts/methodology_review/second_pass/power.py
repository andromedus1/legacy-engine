import json, math, random
r=json.load(open('/private/tmp/claude-501/s/372237379020/scratchpad/pass2/expanded_eval2.json'))
out={}
for ph,ms in r['per_event'].items():
    evs=sorted(ms['1']); W=sum(ms['1'][e][1] for e in evs)
    w=[ms['1'][e][1] for e in evs]; neff=sum(w)**2/sum(x*x for x in w)
    blk={'events':len(evs),'scored_weight':W,'effective_events':neff,'pooled':{m:sum(ms[m][e][0] for e in evs)/W for m in ms}}
    rng=random.Random(7)
    for a,b in (('1','constant-0.5'),('1','row-pooled'),('row-pooled','constant-0.5'),('2','1')):
        def d(sample): return (sum(ms[a][e][0]-ms[b][e][0] for e in sample))/sum(ms['1'][e][1] for e in sample)
        bs=sorted(d(rng.choices(evs,k=len(evs))) for _ in range(5000))
        pt=d(evs); se=(sum((x-sum(bs)/len(bs))**2 for x in bs)/len(bs))**.5
        need=lambda delta: W*(2.80*se/abs(delta))**2 if delta else None
        blk[f'{a} minus {b}']={'point':pt,'se':se,'interval':[bs[124],bs[4874]],
          'matches_needed_80pct_power_if_true_diff_is_observed':need(pt),
          'matches_needed_if_true_diff_0.002':need(0.002),'matches_needed_if_true_diff_0.005':need(0.005),'matches_needed_if_true_diff_0.010':need(0.010)}
    out[ph]=blk
json.dump(out,open('/private/tmp/claude-501/s/372237379020/scratchpad/pass2/power.json','w'),indent=1)
for ph,b in out.items():
    print(ph,b['events'],round(b['scored_weight'],1),'eff events',round(b['effective_events'],1),{k:round(v,5) for k,v in b['pooled'].items()})
    for k,v in b.items():
        if isinstance(v,dict) and 'se' in v: print('  ',k,{a:(round(x,5) if isinstance(x,float) and abs(x)<1 else (round(x) if isinstance(x,float) else [round(y,5) for y in x])) for a,x in v.items()})
