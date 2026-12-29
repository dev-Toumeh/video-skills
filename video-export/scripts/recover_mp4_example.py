import argparse
import mmap
import struct
import subprocess

parser = argparse.ArgumentParser(description="Recover H.264 frames from a partial MP4 with known 4-byte NAL lengths.")
parser.add_argument("partial")
parser.add_argument("reference", help="good MP4 from the same encoder settings")
parser.add_argument("output", help="new raw .h264 file")
parser.add_argument("--offset", required=True, type=int, help="byte offset of the partial file's media payload")
parser.add_argument("--limit", type=int, default=10**9)
args = parser.parse_args()
if args.offset < 0:
    parser.error("--offset must be nonnegative")
def sps(ref):
    b=subprocess.run(['ffmpeg','-v','error','-i',ref,'-c:v','copy','-bsf:v','h264_mp4toannexb','-frames:v','1','-f','h264','-'],capture_output=True, check=True).stdout
    out=b''
    for x in b.split(b'\0\0\1'):
        x=x.rstrip(b'\0')
        if x and x[0]&31 in(7,8): out+=b'\0\0\0\1'+x; print(x[0]&31,x.hex())
    return out
hdr=sps(args.reference);lim=args.limit
if not hdr:
    raise SystemExit('No SPS/PPS found in reference')
f=open(args.partial,'rb');m=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ);N=len(m);q=args.offset;n=0
V={1,5,6}
def ok(q):
    if q+5>N:return None
    L=struct.unpack('>I',m[q:q+4])[0];b=m[q+4]
    return L if 2<=L<6000000 and not b&0x80 and b&31 in V and q+4+L<=N else None
def chain(q):
    for _ in range(2):
        L=ok(q)
        if not L:return False
        q+=4+L
    return True
first=True
with open(args.output,'xb') as o:
    while q<N-5 and n<lim:
        L=ok(q)
        if L:
            t=m[q+4]&31
            if t==6 or first: o.write(hdr); first=False
            o.write(b'\0\0\0\1'+m[q+4:q+4+L]); n+=t in(1,5) and m[q+5]>>7; q+=4+L
        else:
            q+=1
            while q<N-5 and not chain(q): q+=1
print('frames',n)
