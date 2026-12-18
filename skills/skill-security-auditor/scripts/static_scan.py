#!/usr/bin/env python3
"""Minimal read-only helper for auditing skill directories.
Flags potentially risky tokens and surfaces; results require manual review.
"""
from __future__ import annotations
import argparse, os, re, json
PATTERNS = {
    "destructive": [r"\bdelete\b", r"\bremove\b", r"\brm\b", r"\bprune\b", r"\boverwrite\b", r"\barchive\b", r"\bcleanup\b", r"\bkill\b"],
    "network": [r"https?://", r"\bupload\b", r"\bdownload\b", r"\bwebhook\b", r"\bssh\b", r"\bscp\b", r"\bbucket\b", r"\brepo\b", r"\btoken\b", r"\bsecret\b"],
    "exec": [r"curl\s", r"wget\s", r"\bbash\b", r"\bpython\b", r"\bsubprocess\b", r"\bexec\b", r"\bspawn\b", r"\bcommand\b", r"install:"],
    "automation": [r"\bautomation\b", r"\bheartbeat\b", r"\bschedule\b", r"\bmonitor\b", r"\bcron\b", r"\bbackground\b"],
}
TEXT_EXT={'.md','.txt','.yaml','.yml','.json','.py','.sh'}

def scan(root):
    findings=[]
    for dirpath,_,files in os.walk(root):
        for fn in files:
            path=os.path.join(dirpath,fn)
            if os.path.splitext(fn)[1].lower() not in TEXT_EXT and fn!='SKILL.md':
                continue
            try:
                data=open(path,'r',encoding='utf-8',errors='ignore').read()
            except Exception:
                continue
            for cat, regs in PATTERNS.items():
                hits=[]
                for rg in regs:
                    if re.search(rg,data,re.I):
                        hits.append(rg)
                if hits:
                    findings.append({"file":path,"category":cat,"hits":hits})
    return findings

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('root')
    ap.add_argument('--json',action='store_true')
    ns=ap.parse_args()
    out=scan(ns.root)
    if ns.json:
        print(json.dumps(out,ensure_ascii=False,indent=2))
    else:
        for item in out:
            print(f"[{item['category']}] {item['file']} -> {', '.join(item['hits'])}")
