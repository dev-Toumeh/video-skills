"""Zoom sound cues: one wave per zoom burst; loudest moment = fastest zoom frame.
speed (pitch + length) matches the burst length; clip volume follows zoom speed + distance.
Run with --help for inputs. The mono envelope locates cue peaks. Use loud.py to measure stereo levels."""
import argparse, sys, json, subprocess
import numpy as np
from pathlib import Path
from scipy.ndimage import gaussian_filter1d as G
from scipy.signal import find_peaks
def env(library,f,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',str(library/f),'-ac','1','-ar','12000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    r=np.sqrt(G(x*x,600)+1e-12)[::120]           # 10 ms steps
    # centre of the loud part: middle of the region within 4 dB of the peak
    z=np.where(r>r.max()*.63)[0];w=np.where(r>r.max()*.25)[0]
    return dict(f=f,a=a,b=b,peak=float((z[0]+z[-1])/200),w0=w[0]/100,w1=w[-1]/100,db=float(20*np.log10(r.max())))
def bursts(velocity, fps):
    out=[]
    for sg in(1,-1):
        w=np.clip(velocity*sg,0,None);w=G(w,4)
        pk,_=find_peaks(np.r_[0,w,0],height=.2,prominence=.15,distance=30);pk-=1
        for p in pk:
            lo=p
            while lo>0 and w[lo]>.35*w[p]:lo-=1
            hi=p
            while hi<len(w)-1 and w[hi]>.35*w[p]:hi+=1
            out.append(dict(peak=int(p),lo=lo,hi=hi,v=float(w[p]),amt=float(w[lo:hi].sum()/fps),dir=sg))
    return sorted([b for b in out if b['amt']>=.2],key=lambda b:b['peak'])
def plan(velocity, fps, end, cues):
    rows=[];last=[]
    B=bursts(velocity, fps)
    for b in B:
        need=(b['hi']-b['lo'])/fps;best=None
        for e in cues:
            sp=float(np.clip((e['w1']-e['w0'])/need,.6,1.5))
            got=(e['w1']-e['w0'])/sp
            cost=abs(np.log(got/need))*2+abs(np.log(sp))*.7+(.35 if e['dirn']*b['dir']<0 else 0)+(.6 if e['i'] in last[-2:] else 0)+(.1*last.count(e['i']))
            if b['v']>.75 and 'Whooshs slow' in e['f']:cost+=1.5   # too soft for a fast zoom
            if best is None or cost<best[0]:best=(cost,e,sp)
        _,e,sp=best;last.append(e['i'])
        s=np.clip(np.log(b['v']/.2)/np.log(1.5/.2),0,1)*.65+np.clip((b['amt']-.2)/1.0,0,1)*.35
        tgt=-24+10*s;gain=round(tgt-e['db'],1)
        dur=(e['b']-e['a'])/sp;st=b['peak']-e['peak']/sp*fps
        skip=0
        if st<0:skip=-st/fps;st=0
        st=int(round(st));tail=(e['w1']/sp+1.3)            # keep 1.3 s tail, then fade
        n=int(min(dur-skip,tail-skip)*fps);n=min(n,end-st)
        rows.append(dict(b,src=e['f'],a=e['a'],speed=round(sp,3),start=st,frames=n,skip=round(skip,3),gain=gain,target=round(float(tgt),1),peak_s=e['peak']))
    ends={2:-1,3:-1}
    for i,r in enumerate(rows):
        r['track']=2 if ends[2]<=r['start'] else 3
        if ends[r['track']]>r['start']:
            p=[q for q in rows[:i] if q['track']==r['track']][-1];p['frames']=r['start']-p['start']
        ends[r['track']]=r['start']+r['frames']
        r['id']=f"wave_{i+1:02d}_{'in' if r['dir']>0 else 'out'}_f{r['peak']}"
    return rows
def render(rows, output, library, fps):
    output.mkdir(parents=True,exist_ok=True)
    for r in rows:
        d=r['frames']/fps;fo=min(.6,d*.35);fi=.15 if r['skip'] else .01
        af=f"aresample=48000,asetrate={round(48000*r['speed'])},aresample=48000,atrim={r['skip']}:{r['skip']+d:.4f},asetpts=PTS-STARTPTS,afade=t=in:d={fi},afade=t=out:st={d-fo:.4f}:d={fo:.4f},apad=whole_dur={d:.4f}"
        r['file']=str(output/(r['id']+'.wav'))
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(r['a']),'-i',str(library/r['src']),'-af',af,'-ar','48000','-ac','2','-c:a','pcm_s24le',r['file']],check=True)
def place(rows, project, timeline, start):
    sys.path.insert(0,str(Path(__file__).resolve().parents[3] / "resolve-bridge" / "bridge"));import claude_bridge_client as c
    pj = c.studio().GetResolve().GetProjectManager().GetCurrentProject()
    if not pj or pj.GetName() != project:
        raise RuntimeError("Unexpected Resolve project")
    tl = pj.GetCurrentTimeline()
    if not tl or tl.GetName() != timeline:
        raise RuntimeError("Unexpected timeline")
    mp = pj.GetMediaPool()
    for track in (2, 3):
        if tl.GetTrackCount("audio") < track or tl.GetItemListInTrack("audio", track):
            raise RuntimeError(f"Placement needs an existing empty audio track A{track}")
    root=mp.GetRootFolder();old=mp.GetCurrentFolder();bn=mp.AddSubFolder(root,'Zoom waves');mp.SetCurrentFolder(bn)
    it={i.GetClipProperty('File Path'):i for i in mp.ImportMedia([r['file'] for r in rows])};ok=0
    for r in rows:
        x=mp.AppendToTimeline([dict(mediaPoolItem=it[r['file']],startFrame=0,endFrame=r['frames']-1,trackIndex=r['track'],recordFrame=start+r['start'],mediaType=2)])
        if x and x[0]:
            g=x[0].SetProperty('AudioVolume',r['gain']);ok+=1
            print(r['id'],x[0].GetStart()-start-r['start'],x[0].GetDuration()-r['frames'],g,x[0].GetProperty('AudioVolume'))
    mp.SetCurrentFolder(old);print('placed',ok,'of',len(rows))
if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("camera", type=Path, help="camera .npy with rows target X/Y, camera X/Y/Z")
    parser.add_argument("library", type=Path)
    parser.add_argument("cue_list", type=Path, help="JSON rows [relative audio path, in seconds, out seconds, direction]")
    parser.add_argument("output", type=Path)
    parser.add_argument("--fps", type=float, required=True)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--place", action="store_true")
    parser.add_argument("--project")
    parser.add_argument("--timeline")
    parser.add_argument("--start", type=int, help="record frame for Resolve placement")
    args = parser.parse_args()
    args.output = args.output.resolve()
    if args.fps <= 0:
        parser.error("--fps must be positive")
    if args.place and (not args.project or not args.timeline or args.start is None):
        parser.error("--place requires --project, --timeline, and --start")
    camera = np.load(args.camera)
    distances = np.linalg.norm(camera[2:5] - np.vstack([camera[0:2], np.zeros_like(camera[0])]), axis=0)
    velocity = -np.gradient(np.log(distances)) * args.fps
    sources = json.loads(args.cue_list.read_text())
    if not sources:
        parser.error("Provide at least one audio cue")
    cues = [dict(env(args.library, *source[:3]), dirn=source[3], i=i) for i, source in enumerate(sources)]
    rows = plan(velocity, args.fps, len(velocity), cues)
    for r in rows:print(r['id'],'zoom %.2f v %.2f %d-%d'%(r['amt'],r['v'],r['lo'],r['hi']),'|',Path(r['src']).stem,r['a'],'x',r['speed'],'A%d'%r['track'],r['start'],r['frames'],'vol',r['gain'],'lvl',r['target'])
    if args.render or args.place:
        render(rows, args.output, args.library, args.fps)
        for r in rows:   # check: loud-centre frame in the copy vs zoom peak
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',r['file'],'-ac','1','-ar','12000','-f','f32le','-'],capture_output=True).stdout,np.float32)
            q=np.sqrt(G(x*x,600)+1e-12);z=np.where(q>q.max()*.63)[0];r['err']=round(float(r['start']+(z[0]+z[-1])/2/12000*args.fps-r['peak']),1)
            print(r['id'],'peak error frames',r['err'],'level',round(20*np.log10(q.max())+r['gain'],1),'len',len(x)/12000*args.fps-r['frames'])
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "waves.json").write_text(json.dumps(rows, indent=1, default=float))
    if args.place and rows:
        place(rows, args.project, args.timeline, args.start)
