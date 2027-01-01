"""share of real footage, real photos, own drawings and generated pictures in per cent of the time; run after long.py build"""
import json
E=json.load(open('edit.json'));S=json.load(open('sources.json'));c={}
for s in E['shots']:
    n=s['src'];k='generated' if S[n]['licence'].startswith('AI') else 'real with the cable drawn in' if n in('d_lower.mp4','d_hang.mp4','d_morning.mp4','d_night.mp4') else 'drawing' if n.startswith('d_') else 'real photo' if n.endswith('.jpg') or n.startswith('r_') else 'real footage';c[k]=c.get(k,0)+s['to']-s['from']
T=sum(c.values());print({k:round(v/T*100,1) for k,v in c.items()},round(T,2),'s')
