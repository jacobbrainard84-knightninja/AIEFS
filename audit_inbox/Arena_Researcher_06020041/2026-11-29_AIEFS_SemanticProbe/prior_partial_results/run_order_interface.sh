#!/usr/bin/env bash
set -u
out="$(cd "$(dirname "$0")" && pwd)"
core=AIEFGateCore
export PATH="$HOME/.elan/bin:$PATH"
cp "$out/A1OrderSurface_BASE.lean" "$core/A1OrderSurface.lean"
cp "$out/A1OrderPins.lean" "$core/A1OrderPins.lean"
unshare -rn lake build AIEFGateCore.A1OrderPins > "$out/order_baseline.log.txt" 2>&1
baseline=$?
echo "baseline build: $baseline"
if [ "$baseline" -ne 0 ]; then tail -30 "$out/order_baseline.log.txt"; exit 1; fi
for m in M05 M06 M08 M09; do
  python3 - "$m" "$out" "$core/A1OrderSurface.lean" <<'PY'
import sys
m,out,target=sys.argv[1:]; s=open(out+'/A1OrderSurface_BASE.lean').read()
a=s.index('def '+m+' '); b=s.find('\ndef ',a+4); b=b if b>=0 else s.index('\nend\n',a)
part=s[a:b]
if m=='M05': old='weightsNext c s i j'; new='s.weights i j'
elif m=='M06': old='(coherenceNext c s)'; new='s.coherence'
elif m=='M08': old='oldest s j'; new='s.history ⟨d, Nat.lt_succ_self d⟩ j'
else: old='c.omega c.tau 1'; new='(fun _ => 0) c.tau 1'
assert part.count(old)==1,(m,part)
s=s[:a]+part.replace(old,new)+s[b:]
open(target,'w').write(s); open(out+'/'+m+'_producer.lean','w').write(s)
PY
  unshare -rn lake build AIEFGateCore.A1OrderSurface > "$out/${m}_producer.log.txt" 2>&1
  ps=$?; echo "$m producer: $ps"
  if [ "$ps" -eq 0 ]; then
    unshare -rn lake env lean "$core/A1OrderPins.lean" > "$out/${m}_order_consumer.log.txt" 2>&1
    cs=$?; echo "$m consumer: $cs"; grep -E 'error:|M0[5689]_pin' "$out/${m}_order_consumer.log.txt" | tail -6
  else echo "$m consumer: not run"; fi
done
cp "$out/A1OrderSurface_BASE.lean" "$core/A1OrderSurface.lean"
unshare -rn lake build AIEFGateCore.A1OrderPins > "$out/order_restored.log.txt" 2>&1
echo "restored build: $?"
