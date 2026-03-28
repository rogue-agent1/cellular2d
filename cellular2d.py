#!/usr/bin/env python3
"""2D cellular automata — Life, Seeds, Wireworld, custom rules."""
import sys, random, time
RULES={"life":"B3/S23","seeds":"B2/S","diamoeba":"B35678/S5678","daynight":"B3678/S34678","highlife":"B36/S23"}
def parse_rule(rule):
    birth=set(); survive=set()
    for part in rule.split("/"):
        if part.startswith("B"): birth={int(c) for c in part[1:]}
        elif part.startswith("S"): survive={int(c) for c in part[1:]}
    return birth, survive
def step(grid, birth, survive):
    h,w=len(grid),len(grid[0]); new=[[0]*w for _ in range(h)]
    for r in range(h):
        for c in range(w):
            n=sum(grid[(r+dr)%h][(c+dc)%w] for dr in(-1,0,1) for dc in(-1,0,1) if dr or dc)
            if grid[r][c]: new[r][c]=1 if n in survive else 0
            else: new[r][c]=1 if n in birth else 0
    return new
def cli():
    rule_name=sys.argv[1] if len(sys.argv)>1 else "life"
    rule=RULES.get(rule_name, rule_name); birth,survive=parse_rule(rule)
    w,h=60,25; grid=[[random.randint(0,1) if random.random()<0.3 else 0 for _ in range(w)] for _ in range(h)]
    steps=int(sys.argv[2]) if len(sys.argv)>2 else 30
    for s in range(steps):
        print(f"\033[2J\033[H{rule_name} ({rule}) Gen {s}")
        for row in grid: print("".join("█" if c else " " for c in row))
        grid=step(grid, birth, survive); time.sleep(0.15)
if __name__=="__main__": cli()
