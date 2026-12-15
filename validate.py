#!/usr/bin/env python3
"""wdd: forbidden-claim checker. No network."""
import sys,json
BAD=["最有效","第一名","100%","根治","全网最低","保证治愈","销量第一"]
def check(t): return {"hits":[b for b in BAD if b in t],"pass":not any(b in t for b in BAD)}
if __name__=="__main__": print(json.dumps(check(sys.stdin.read()),ensure_ascii=False))
