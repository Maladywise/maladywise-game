import json,sys,glob,importlib.util,os,re
mod=sys.argv[1]
spec=importlib.util.spec_from_file_location("b",mod); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
EXTRA=m.EXTRA
# existing questions across the whole corpus, for duplicate checking
seen={}; sets={}
for f in glob.glob('zebritis/puzzles/*.json'):
    for r in json.load(open(f)):
        for p in r['prompts']:
            seen.setdefault(p['q'].strip().lower(), r['date'])
            sets[p['q']] = (r['date'], set(a[0].strip().lower() for a in p['a']))
errs=[]
for d,ps in EXTRA.items():
    for p in ps:
        q=p['q'].strip().lower()
        if q in seen: errs.append(f"{d}: duplicate question (also {seen[q]}): {p['q'][:50]}")
        mine=set(a[0].strip().lower() for a in p['a'])
        for oq,(odate,oset) in sets.items():
            ov=len(mine & oset)/max(1,min(len(mine),len(oset)))
            if ov>=0.75: errs.append(f"{d}: {int(ov*100)}% same answers as {odate} \"{oq[:45]}\" <- {p['q'][:45]}")
        vals=[a[1] for a in p['a']]
        if sorted(set(vals)-{1,3,6,10,20}): errs.append(f"{d}: bad rarity {set(vals)} in {p['q'][:40]}")
        if vals.count(20)!=1: errs.append(f"{d}: {vals.count(20)} unicorns in {p['q'][:40]}")
        if len(p['a'])<6: errs.append(f"{d}: only {len(p['a'])} answers in {p['q'][:40]}")
        names=[a[0].lower() for a in p['a']]
        if len(set(names))!=len(names): errs.append(f"{d}: duplicate answer in {p['q'][:40]}")
        for a in p['a']:
            if len(a)<3 or not isinstance(a[2],list): errs.append(f"{d}: bad answer shape {a[0]}")
if errs:
    print("FAILED"); [print(' -',e) for e in errs]; sys.exit(1)
# merge
f='zebritis/puzzles/2027-01.json'
data=json.load(open(f))
n=0
for r in data:
    for p in EXTRA.get(r['date'],[]):
        r['prompts'].append(p); n+=1
json.dump(data, open(f,'w'), ensure_ascii=False, indent=1)
print('merged', n, 'prompts')
counts={}
for r in data: counts[len(r['prompts'])]=counts.get(len(r['prompts']),0)+1
print('prompts per day now:', counts)
