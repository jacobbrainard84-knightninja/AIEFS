#!/usr/bin/env python3
"""Wave 2 preliminary mechanical extraction at f1ea145; not a Lean parser.

Outputs line and verbatim signature spans, preliminary all-field text hits,
private declaration counts. Does not interpret proofs, elaborate Lean variables,
or adjudicate ledger relevance. Run from repository root. Engine NOT RUN.
"""
import csv, io, json, pathlib, re, subprocess
SHA = 'f1ea145ff127eeed8ba2496545b401b034ccdeb1'
NAMES = ('GronwallEnvelope', 'DiscreteHalanay', 'WeightUpdate', 'Freeze',
         'EngineWitness', 'EngineStepRef', 'MatrixPhaseBridge', 'Bridge')
BASE = 'lean/AIEFGateCore/AIEFGateCore/'
OUT = pathlib.Path('audit_inbox/Arena_Integrator_01/evidence_files/wave2_parta_extraction_f1ea145.json')
def git(path):
    return subprocess.check_output(['git', 'show', f'{SHA}:{path}']).decode('utf-8')
def strip_comments(s):
    out = list(s); i = 0; depth = 0
    while i < len(s):
        if not depth and s[i:i+2] == '--':
            end=s.find('\n',i); end=len(s) if end<0 else end
            for j in range(i,end): out[j]=' '
            i=end; continue
        if s[i:i+2]=='/-':
            depth+=1; out[i:i+2]=[' ',' ']; i+=2; continue
        if depth and s[i:i+2]=='-/':
            depth-=1; out[i:i+2]=[' ',' ']; i+=2; continue
        if depth and s[i]!='\n': out[i]=' '
        i+=1
    return ''.join(out)
DECL = re.compile(r'^[ \t]*(?:@\[[^\]]*\][ \t]*)?(?:(?:private|protected|noncomputable|partial)[ \t]+)*(theorem|lemma|def|abbrev|structure|instance)\s+([A-Za-z_][A-Za-z0-9_\'.]*)', re.M)
def signature_end(s, start):
    depth=0
    for i in range(start,len(s)):
        c=s[i]
        if c in '({[⟨⦃': depth+=1
        elif c in ')}]⟩⦄': depth=max(0,depth-1)
        elif depth==0 and s[i:i+2]==':=': return i
    raise ValueError('signature terminator not found')
def tokenhit(text, term):
    return bool(re.search(r'(?<![\w])'+re.escape(term)+r'(?![\w])',text))
claims=list(csv.DictReader(io.StringIO(git('registry/claims.csv'))))
report={'subject_sha':SHA,'method':'Text extraction only, not Lean elaboration. All CSV rows and fields searched for exact basename, module stem, full path, and each declaration name using token boundaries. Matches are text hits, not adjudicated semantic coverage. Section variable binders are not resolved.', 'claims_rows':len(claims),'files':[]}
for name in NAMES:
    path=BASE+name+'.lean'; raw=git(path); code=strip_comments(raw); ds=[]; private=[]
    for m in DECL.finditer(code):
        kind, decl=m.groups(); isprivate=bool(re.search(r'\bprivate\b',m.group(0)))
        line=code.count('\n',0,m.start())+1
        if isprivate: private.append({'name':decl,'kind':kind,'line':line}); continue
        if kind not in ('theorem','lemma'): continue
        end=signature_end(code,m.start())
        hits=[]
        for row in claims:
            for field,value in row.items():
                for term in (path, name+'.lean', 'AIEFGateCore.'+name, decl):
                    if term and tokenhit(value or '',term):
                        hits.append({'claim_id':row['claim_id'],'field':field,'term':term})
        ds.append({'name':decl,'kind':kind,'line':line,'signature_verbatim':raw[m.start():end].strip(),'ledger_text_hits':hits})
    report['files'].append({'path':path,'public_theorem_lemma_count':len(ds),'private_declarations':private,'declarations':ds})
OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(OUT, 'public:', sum(len(f['declarations']) for f in report['files']), 'private:', sum(len(f['private_declarations']) for f in report['files']))
