import json,subprocess,re,numpy as np
import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description="Measure stereo loudness of a rendered zoom cue plan.")
parser.add_argument("plan", type=Path, help="waves.json from waves.py --render")
args = parser.parse_args()
rows = json.loads(args.plan.read_text())
def mom(f):
    e=subprocess.run(['ffmpeg','-nostats','-hide_banner','-i',f,'-af','apad=pad_dur=1,ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return max(float(x) for x in re.findall(r'M:\s*(-?[\d.]+)',e))
for i,r in enumerate(rows):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',r['file'],'-f','f32le','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
    st=20*np.log10(np.sqrt((x**2).mean()))-20*np.log10(np.sqrt((x.mean(1)**2).mean()))
    r['M']=mom(r['file']);rms=r['M']+r['gain']
    print(i+1,r['start'],r['peak'],r['src'][-22:],'v %.2f amt %.2f'%(r['v'],r['amt']),'mono target',r['target'],'true momentary LUFS %.1f'%rms,'diff %.1f'%(rms-r['target']),'mono loss %.1f'%st)
# re-level: momentary LUFS (K-weighted, stereo), speed 80% + distance 20%, -31..-20; only clips whose volume is still ours
json.dump({r['id']:r['gain'] for r in rows},(args.plan.parent / 'gains_before.json').open('w'))
new={}
for r in rows:
    s=np.clip(np.log(r['v']/.2)/np.log(7.5),0,1)*.8+np.clip(r['amt']-.2,0,1)*.2
    r['target']=round(float(-31+11*s),1);new[r['id']]=(r['gain'],round(r['target']-r['M'],1),r['target'],r['src'],r['M']+r['gain'])
    r['gain']=new[r['id']][1]
json.dump(new,(args.plan.parent / 'gains_new.json').open('w'));json.dump(rows,args.plan.open('w'),indent=1)
