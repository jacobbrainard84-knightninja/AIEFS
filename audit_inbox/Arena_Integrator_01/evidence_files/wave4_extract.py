import csv,io,json,re,subprocess,pathlib
sha='2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b'
base='lean/AIEFGateCore/AIEFGateCore/'
names=['PhaseIncrement','PhaseCoherence','CoherenceMotion','FrequencyLock']
def show(p):return subprocess.check_output(['git','show',sha+':'+p]).decode()
def strip(s):
 o=list(s);i=0;d=0
 while i<len(s):
  if not d and s[i:i+2]=='--':
   k=s.find('\n',i);k=len(s) if k<0 else k
   for q in range(i,k):o[q]=' '
   i=k;continue
  if s[i:i+2]=='/-':d+=1;o[i:i+2]=[' ',' '];i+=2;continue
  if d and s[i:i+2]=='-/':d-=1;o[i:i+2]=[' ',' '];i+=2;continue
  if d and s[i]!='\n':o[i]=' '
  i+=1
 assert d==0
 return ''.join(o)
pat=re.compile(r'^[ \t]*(?:@\[[^\]]*\][ \t]*)?(?:(?:private|protected|noncomputable|partial)[ \t]+)*(theorem|lemma|def|structure|example|abbrev|instance)\b(?:[ \t]+([A-Za-z_][A-Za-z0-9_\'.]*))?',re.M)
def end(c,start):
 depth=0
 for i in range(start,len(c)-1):
  if c[i] in '({[⟨⦃':depth+=1
  elif c[i] in ')}]⟩⦄':depth-=1
  elif depth==0 and c[i:i+2]==':=':
   line=c[c.rfind('\n',start,i)+1:i]
   if re.search(r'\blet\b',line):continue
   return i
 raise ValueError('no top-level assignment')
def hit(s,t):return bool(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',s or ''))
rows=list(csv.DictReader(io.StringIO(show('registry/claims.csv'))))
out={'subject_sha':sha,'claim_rows':len(rows),'method':'Comment-stripped source text; captures private declarations, signatures before proof assignment, and literal all-field ledger hits. Section variable binders not elaborated. This is not a Lean parser.','files':[]}
for n in names:
 path=base+n+'.lean';raw=show(path);code=strip(raw);decl=[];defs=[];counts={};prints=[]
 for m in pat.finditer(code):
  kind,name=m.groups();private=bool(re.search(r'\bprivate\b',m.group(0)));line=code.count('\n',0,m.start())+1;counts[kind]=counts.get(kind,0)+1
  if kind=='def':defs.append({'name':name,'line':line,'private':private})
  if kind not in ('lemma','theorem'):continue
  assert name
  sig=raw[m.start():end(code,m.start())].strip()
  hits=[]
  for r in rows:
   for k,v in r.items():
    for term in (path,n+'.lean','AIEFGateCore.'+n,name):
     if hit(v,term):hits.append({'claim_id':r['claim_id'],'field':k,'term':term})
  decl.append({'name':name,'kind':kind,'line':line,'private':private,'signature_verbatim':sig,'ledger_text_hits':hits})
 for m in re.finditer(r'^[ \t]*#print[ \t]+axioms[ \t]+([^\s]+)',code,re.M):prints.append({'name':m.group(1),'line':code.count('\n',0,m.start())+1})
 out['files'].append({'path':path,'kinds':counts,'private_theorems':sum(d['private'] for d in decl),'defs':defs,'print_axioms':prints,'declarations':decl})
p=pathlib.Path('audit_inbox/Arena_Integrator_01/evidence_files/wave4_extraction_2c4a460.json');p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for f in out['files']:print(f['path'],len(f['declarations']),f['private_theorems'],f['kinds'],'hits',sum(len(d['ledger_text_hits']) for d in f['declarations']))
