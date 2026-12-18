#!/usr/bin/env python3
"""Binary calibration on externally matched, independent predictions (CSV probability,target)."""
import argparse,csv,json,math,sys

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('csv');p.add_argument('--bins',type=int,default=10);a=p.parse_args()
    try:
        if not 2<=a.bins<=100:raise ValueError('bins 2..100 required')
        bins=[[] for _ in range(a.bins)];n=0;sq=0
        with open(a.csv,encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f,strict=True)
            if not {'probability','target'}<=set(reader.fieldnames or []):raise ValueError('requires probability,target')
            for r in reader:
                x,y=float(r['probability']),int(r['target'])
                if not math.isfinite(x) or not 0<=x<=1 or y not in (0,1):raise ValueError('invalid probability or binary target')
                bins[min(int(x*a.bins),a.bins-1)].append((x,y));n+=1;sq+=(x-y)**2
        out=[];ece=0
        for i,b in enumerate(bins):
            if not b:continue
            conf=sum(x for x,y in b)/len(b);freq=sum(y for x,y in b)/len(b);ece+=len(b)/n*abs(conf-freq);out.append({'bin':i,'n':len(b),'mean_probability':conf,'positive_rate':freq})
        status='PASS' if n else 'INCONCLUSIVE';print(json.dumps({'status':status,'n':n,'brier':sq/n if n else None,'ece':ece if n else None,'bins':out,'limitations':'Descriptive binary calibration only; no matching, sampling, confidence intervals or acceptance threshold validation.'},indent=2));return 0 if n else 3
    except (OSError,ValueError,TypeError,csv.Error) as e:print(json.dumps({'status':'ERROR','error':str(e)}));return 2
if __name__=='__main__':sys.exit(main())
