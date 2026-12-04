import os, json;
a, b= zip(*[y for y in zip(*json.load(open(os.environ.get('MAKEFUN_INPUT_DIR', '/input')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0])).values()) if y [1]>.2]);
n=[sorted(d)[len(b)//10] for d in zip(*[iter(b)]*(len(b)//5))];
i=n.index(max(n))*(len(b)//5);
while b[i]>n[1]*1.1: i-=1;
json.dump(dict(onset_time=None if a[-1]<a[0]+14 or max(n)<n[1]*1.1 else a[i+1], label='insufficient_data'if a[-1]<a[0]+14 else'no_change'if max(n)<n[1]*1.1 else'spike_recovery'if n[-1]<max(n)*.8 else'sustained_rise'if n[-1]>n[-2]*1.1 else'step_stable'), open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR', '/input'))[0][:-2]+'out','w'))