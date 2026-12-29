# real zoom/pan of the rendered video, every 2nd frame, vs camera keys
import argparse
import subprocess
import numpy as np
import cv2

parser = argparse.ArgumentParser(description="Measure zoom and pan in a rendered video using optical flow.")
parser.add_argument("video")
parser.add_argument("output", help="output .npy file")
args = parser.parse_args()
W,H=270,480
p=subprocess.Popen(['ffmpeg','-v','error','-i',args.video,'-an','-vf',f"select='not(mod(n,2))',scale={W}:{H}",'-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
prev=None;out=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H:break
    g=np.frombuffer(b,np.uint8).reshape(H,W)
    if prev is not None:
        q=cv2.goodFeaturesToTrack(prev,200,.01,8);r=(np.nan,)*3
        if q is not None and len(q)>8:
            n,st,_=cv2.calcOpticalFlowPyrLK(prev,g,q,None);st=st.ravel()==1
            if st.sum()>8:
                M,_=cv2.estimateAffinePartial2D(q[st],n[st],ransacReprojThreshold=1)
                if M is not None:
                    c=M[:,:2]@[W/2,H/2]+M[:,2]-[W/2,H/2];r=(np.log(np.hypot(M[0,0],M[1,0])),np.hypot(*c)*8,np.degrees(np.arctan2(M[1,0],M[0,0])))
        out.append(r)
    prev=g
if p.wait():
    raise SystemExit('FFmpeg could not decode the input video')
np.save(args.output,np.array(out));print(len(out))
