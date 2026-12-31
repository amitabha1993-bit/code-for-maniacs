"""Markdown analytics report. Stdlib only."""
def build_report(rows,group_field,metric_field,title="Analytics Report"):
    if not rows: raise ValueError("rows required")
    groups={}
    for r in rows:
        if metric_field not in r: raise ValueError(f"missing {metric_field}")
        groups.setdefault(r.get(group_field),[]).append(float(r[metric_field]))
    total=sum(sum(v) for v in groups.values())
    lines=[f"# {title}","",f"Rows: {len(rows)}  |  Total {metric_field}: {total:.2f}","",
           f"| {group_field} | count | total | mean | share % |","|---|---|---|---|---|"]
    ranked=sorted(groups.items(),key=lambda kv:sum(kv[1]),reverse=True)
    for g,vals in ranked:
        s=sum(vals)
        lines.append(f"| {g} | {len(vals)} | {s:.2f} | {s/len(vals):.2f} | "
                     f"{(s/total*100 if total else 0):.1f} |")
    lines += ["",f"Top {group_field}: **{ranked[0][0]}**"]
    return "\n".join(lines)+"\n"
if __name__=="__main__":
    print(build_report([{"city":"Kolkata","amt":100},{"city":"Delhi","amt":50},
                        {"city":"Kolkata","amt":50}],"city","amt"))
