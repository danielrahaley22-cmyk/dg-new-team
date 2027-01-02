"""Build the New Team export for refresh.py straight from the daily Megatix Order Completed Report CSV (the email attachment).
Usage: python3 megatix_email.py REPORT.csv REPO_DIR "YYYY-MM-DD HH:MM" /tmp/unused.json /tmp/export.csv
Keep REPORT.csv outside the repo (it holds customer details). Prints the MANAGER line values for refresh.py --manager."""
import csv,sys,json,re,collections
from datetime import datetime,timedelta
csvp,repo,cut=sys.argv[1],sys.argv[2],sys.argv[3]
cut=datetime.strptime(cut,"%Y-%m-%d %H:%M")
html=open(repo+"/index.html").read()
roster=json.loads(re.search(r"const ROSTER = (\[.*?\]);",html,re.S).group(1))
names={}
keys=set()
for n,c,s in roster: keys.add((c,s)); names[(c,s)]=n
keys.add(("SUSANDG","Brisbane")); names[("SUSANDG","Brisbane")]="Susan"
S={'Melbourne','Sydney','Brisbane','Perth','Adelaide'}
agg=collections.defaultdict(lambda:[0,0,None])
for x in csv.DictReader(open(csvp,encoding='utf-8-sig')):
    c=x['discount'].upper()
    if not c: continue
    st=x['event_name'].split(' - ')[1].split(' 2027')[0]
    if (c,st) not in keys: continue
    t=datetime.strptime(x['completed_at'],"%Y-%m-%d %H:%M:%S")
    if t>cut: continue
    q=int(x['quantity'] or 0)
    if c=='AVA10DG' and st=='Melbourne' and t<datetime(2026,11,16): continue
    a=agg[(c,st)]; a[0]+=q
    if t>cut-timedelta(days=7): a[1]+=q
    if a[2] is None or t>a[2]: a[2]=t
rows={k:v for k,v in agg.items() if v[0]>0}
json.dump({f"{k[0]}|{k[1]}":[v[0],v[1],v[2].strftime("%d %b %Y %H:%M")] for k,v in rows.items()},open(sys.argv[4],"w"))
print(len(rows),sum(v[0] for v in rows.values()),sum(v[1] for v in rows.values()))
# manager
mg=[0,0,None]
for x in csv.DictReader(open(csvp,encoding='utf-8-sig')):
    if x['discount'].upper()=='DANIELR5' and x['event_name'].endswith('Melbourne 2027'):
        t=datetime.strptime(x['completed_at'],"%Y-%m-%d %H:%M:%S")
        if t>cut: continue
        q=int(x['quantity']); mg[0]+=q
        if t>cut-timedelta(days=7): mg[1]+=q
        if mg[2] is None or t>mg[2]: mg[2]=t
print("MANAGER",mg[0],mg[1],mg[2].strftime("%d %b %Y %H:%M"))
w=csv.writer(open(sys.argv[5],"w"))
w.writerow(["New team export (built from Megatix email)"]); w.writerow([]);w.writerow([])
w.writerow(["Code","Promoter","Event state","Tickets","Orders","Total ($)","Last 7 days tix","Last sale"])
for k,v in sorted(rows.items(),key=lambda kv:-kv[1][0]):
    w.writerow([k[0],names[k],k[1],v[0],0,0,v[1],v[2].strftime("%d %b %Y %H:%M")])
