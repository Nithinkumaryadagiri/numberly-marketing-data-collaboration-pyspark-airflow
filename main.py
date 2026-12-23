def clean_partner_rows(rows):
    seen=set(); out=[]
    for r in rows:
        key=(r["partner"],r["hashed_id"],r["campaign"])
        if key in seen or not r["hashed_id"]: continue
        seen.add(key); out.append({**r,"spend":round(float(r["spend"]),2)})
    return out
def audience_overlap(a,b,min_cohort=3):
    overlap=set(a)&set(b)
    return {"overlap":len(overlap) if len(overlap)>=min_cohort else 0,"suppressed":len(overlap)<min_cohort}
def campaign_kpis(rows):
    spend=sum(r["spend"] for r in rows); conv=sum(r["conversions"] for r in rows)
    return {"spend":round(spend,2),"conversions":conv,"cpa":round(spend/conv,2) if conv else None}
def dag_order(tasks):
    done=[]; pending=dict(tasks)
    while pending:
        ready=[k for k,v in pending.items() if all(d in done for d in v)]
        if not ready: raise ValueError("cycle")
        for k in sorted(ready): done.append(k); del pending[k]
    return done
def demo():
    rows=clean_partner_rows([{"partner":"brand","hashed_id":"a1","campaign":"c1","spend":120.5,"conversions":6},{"partner":"brand","hashed_id":"a1","campaign":"c1","spend":120.5,"conversions":6},{"partner":"retail","hashed_id":"b2","campaign":"c1","spend":80,"conversions":4}])
    print("clean rows",len(rows)); print("kpis",campaign_kpis(rows)); print("overlap",audience_overlap(["a","b","c"],["b","c","d"])); print("dag",dag_order({"extract":[],"clean":["extract"],"count":["clean"],"dashboard":["count"]}))
if __name__=="__main__": demo()
