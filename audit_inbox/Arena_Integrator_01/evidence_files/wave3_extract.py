import csv,io,json,re,subprocess,pathlib
sha='2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b'
names=['GateMap','HistoryBuffer','WindowMax','EmaWrapInvariant','WrapBridge','CausalEMATracking','EMAFiniteSum','EmaNearUnit']
base='lean/AIEFGateCore/AIEFGateCore/'
def show(path): return subprocess.check_output(['git','show',f'{sha}:{path}']).decode()
def clean(s):
 out=list(s);i=0;depth=0
 while i<len(s):
  if not depth and s[i:i+2]=='--':
   k=s.find('\n',i);k=len(s) if k==-1 else k
   for q in range(i,k):out[q]=' '
   i=k;continue
  if s[i:i+2]=='/-': depth+=1;out[i:i+2]=[' ',' '];i+=2;continue
  if depth and s[i:i+2]=='-/':depth-=1;out[i:i+2]=[' ',' '];i+=2;continue
  if depth and s[i]!='\n':out[i]=' '
  i+=1
 if depth:raise ValueError('unclosed comment')
 return ''.join(out)
def end(c,start):
 depth=0
 for i in range(start,len(c)-1):
  if c[i] in '({[⟨⦃':depth+=1
  elif c[i] in ')}]⟩⦄':depth-=1
  elif depth==0 and c[i:i+2]==':=':
   line=c[c.rfind('\n',start,i)+1:i]
   if re.search(r'\blet\b',line):continue
   return i
 raise ValueError('no := found')
pat=re.compile(r'^[ \t]*(?:@\[[^\]]*\][ \t]*)?(?:(?:private|protected|noncomputable|partial)[ \t]+)*(theorem|lemma|def|structure|example|abbrev|instance)\b(?:[ \t]+([A-Za-z_][A-Za-z0-9_\'.]*))?',re.M)
def hit(s,t):return bool(re.search(r'(?<!\w)'+re.escape(t)+r'(?!\w)',s or ''))
claims=list(csv.DictReader(io.StringIO(show('registry/claims.csv'))))
report={'subject_sha':sha,'ledger_rows':len(claims),'limitations':'Text extraction only; private declarations counted by modifier, section variable binders not elaborated; exact search terms and text hits are not semantic coverage.','files':[]}
for n in names:
 path=base+n+'.lean';raw=show(path);code=clean(raw);decl=[];counts={};priv=[]
 for m in pat.finditer(code):
  kind,name=m.groups(); line=code.count('\n',0,m.start())+1;counts[kind]=counts.get(kind,0)+1
  isprivate='private' in m.group(0).split()
  if isprivate:priv.append({'name':name,'kind':kind,'line':line})
  if kind not in ('theorem','lemma') or isprivate:continue
  if not name:raise ValueError((n,line))
  sig=raw[m.start():end(code,m.start())].strip()
  hits=[]
  for r in claims:
   for k,v in r.items():
    for t in (path,n+'.lean','AIEFGateCore.'+n,name):
     if hit(v,t):hits.append({'claim_id':r['claim_id'],'field':k,'term':t})
  decl.append({'name':name,'kind':kind,'line':line,'signature_verbatim':sig,'ledger_text_hits':hits})
 report['files'].append({'path':path,'kinds':counts,'private':priv,'declarations':decl})
out=pathlib.Path('audit_inbox/Arena_Integrator_01/evidence_files/wave3_extraction_2c4a460.json');out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
for f in report['files']:
 print(f['path'].split('/')[-1],len(f['declarations']),f['kinds'],'private',len(f['private']),'namehits',sum(any(h['term']==d['name'] for h in d['ledger_text_hits']) for d in f['declarations']))
print('total',sum(len(f['declarations']) for f in report['files']))
