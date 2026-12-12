#!/usr/bin/env python3
"""STATUSRC1 harness: stdlib only; ea8116b0 + SLOT-ORDER-PROVEN tokens in STATUSRC1-AUDIT.md."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUSRC1-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-statusrc1")
TOKENS=["ea8116b0c7cec75e35359ac709abfc5e1d67835d","SLOT-ORDER-PROVEN","STATUS63-CURRENT"]
EA="ea8116b0c7cec75e35359ac709abfc5e1d67835d"
def check(path):
    if not os.path.lexists(path): return [f"audit absent: {path}"]
    text=open(path,encoding="utf-8",errors="replace").read()
    return [f"audit token missing: {t!r}" for t in TOKENS if t not in text]
def main():
    seed="--seed" in sys.argv; target=AUDIT
    args=[a for a in sys.argv[1:] if a!="--seed"]
    if args: target=args[0] if os.path.isabs(args[0]) else os.path.join(ROOT,args[0])
    if seed:
        os.makedirs(SCRATCH,exist_ok=True); target=os.path.join(SCRATCH,"seed-audit.md")
        text=open(AUDIT,encoding="utf-8").read(); flipped=text.replace(EA,EA[:-1]+"e")
        assert flipped!=text; open(target,"w",encoding="utf-8").write(flipped)
        print(f"SEED flipped token {EA}->{'...35e'} in {target}")
    fails=check(target)
    for f in fails: print(f"FAIL {f}")
    if seed: shutil.rmtree(SCRATCH,ignore_errors=True)
    if fails: print(f"RESULT FAIL ({len(fails)} fails)"); return 1
    print("RESULT PASS"); return 0
if __name__=="__main__": sys.exit(main())
