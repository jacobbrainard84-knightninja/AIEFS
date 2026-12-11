import subprocess, re, json, sys
PIN='2c4a460'
MODS=['HeteroStepRef','HeteroGuard','ReachableQueue','QueueComposition']

def blank_comments(txt):
    out=[];i=0;depth=0;n=len(txt)
    while i<n:
        if depth==0 and txt.startswith('/-',i): depth=1;i+=2;continue
        if depth>0:
            if txt.startswith('/-',i): depth+=1;i+=2;continue
            if txt.startswith('-/',i): depth-=1;i+=2;continue
            out.append('\n' if txt[i]=='\n' else ' ');i+=1;continue
        if txt.startswith('--',i):
            while i<n and txt[i]!='\n': i+=1
            continue
        out.append(txt[i]);i+=1
    return ''.join(out)

DECL=re.compile(r'^[ \t]*(?:@\[[^\]]*\][ \t]*)*((?:(?:private|protected|noncomputable|scoped)[ \t]+)*)(theorem|lemma|def|abbrev)[ \t]+([^\s:({\[\]⦃]+)', re.M)

res={}
for m in MODS:
    raw=subprocess.run(['git','show',f'{PIN}:lean/AIEFGateCore/AIEFGateCore/{m}.lean'],capture_output=True,text=True).stdout
    lines=raw.split('\n')
    blanked=blank_comments(raw)
    bl=blanked.split('\n')
    decls=[]
    for mm in DECL.finditer(blanked):
        mods_kw, kind, name = mm.group(1), mm.group(2), mm.group(3)
        line=blanked[:mm.start()].count('\n')+1
        decls.append({'name':name,'kind':kind,'line':line,'private':'private' in mods_kw})
    # #print axioms commands: lines in raw starting with #print axioms (not in comments)
    pax=[]
    for i,l in enumerate(bl,1):
        if l.strip().startswith('#print axioms'):
            pax.append(i)
    # count occurrences of the phrase anywhere in RAW (incl comments)
    pax_raw=[i for i,l in enumerate(lines,1) if '#print axioms' in l]
    res[m]={'lines':len(lines),'blob':subprocess.run(['git','rev-parse',f'{PIN}:lean/AIEFGateCore/AIEFGateCore/{m}.lean'],capture_output=True,text=True).stdout.strip(),
            'decls':decls,'print_axioms_cmd_lines':pax,'print_axioms_raw_lines':pax_raw,
            'counts':{'theorem':sum(1 for d in decls if d['kind']=='theorem'),
                      'lemma':sum(1 for d in decls if d['kind']=='lemma'),
                      'def':sum(1 for d in decls if d['kind']=='def'),
                      'abbrev':sum(1 for d in decls if d['kind']=='abbrev'),
                      'private':sum(1 for d in decls if d['private'])}}
json.dump(res,open('/tmp/aic03_job/my_extract.json','w'),indent=1)
print(f"{'module':18s} {'thm':>4s} {'lem':>4s} {'def':>4s} {'abv':>4s} {'priv':>5s} {'pax':>4s} {'lines':>6s}")
for m,r in res.items():
    c=r['counts']
    print(f"{m:18s} {c['theorem']:4d} {c['lemma']:4d} {c['def']:4d} {c['abbrev']:4d} {c['private']:5d} {len(r['print_axioms_cmd_lines']):4d} {r['lines']:6d}")
tot={k:sum(r['counts'][k] for r in res.values()) for k in ('theorem','lemma','def','abbrev','private')}
print("TOTAL", tot, "| pax:", sum(len(r['print_axioms_cmd_lines']) for r in res.values()))
