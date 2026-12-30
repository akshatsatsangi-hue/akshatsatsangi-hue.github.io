from pathlib import Path
import sys, subprocess, numpy as np
# Original abstract thermal-field visualization. No captured participant data.
ROOT = Path(__file__).resolve().parents[1]
ffmpeg = sys.argv[1]
W,H,FPS,FRAMES=960,540,20,200
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
x=xx/W; y=yy/H; tau=2*np.pi
# Deliberately quiet background on left; stronger contours on right.
mask=np.clip((x-.22)/.68,0,1)**1.8
palette=np.array([[14,34,47],[20,56,72],[22,83,94],[41,123,128],[136,157,114],[194,131,69]], dtype=np.float32)
def frame(k):
    t=tau*k/FRAMES
    X=x+.04*np.sin(t+.9*y)
    Y=y+.035*np.cos(t+2*x)
    z=.45*np.exp(-(((X-.83)/.40)**2+((Y-.43)/.58)**2))
    z+=.34*np.exp(-(((X-.72)/.31)**2+((Y-.72)/.28)**2))
    z+=.28*np.exp(-(((X-.96)/.28)**2+((Y-.12)/.34)**2))
    z+=.07*np.sin(15*X+5*Y+np.sin(t))*np.sin(9*Y-3*X+np.cos(t))
    z=np.clip(z,0,.999)
    u=z*(len(palette)-1)
    idx=np.floor(u).astype(np.int16)
    blend=(u-idx)[...,None]
    col=palette[idx]*(1-blend)+palette[idx+1]*blend
    # Thin, restrained thermal isotherms. No rapidly flashing or artificial claims.
    contour=np.exp(-((np.sin(28*z)/.11)**2))*.17
    col=col*(1-contour[...,None])+np.array([120,182,166])*contour[...,None]
    # Grid softly suggests an engineering measurement plane.
    grid=(np.exp(-((np.sin(x*tau*16)/.055)**2))+np.exp(-((np.sin(y*tau*10)/.055)**2)))*.035
    col=col*(1-grid[...,None])+np.array([129,175,178])*grid[...,None]
    base=np.array([14,34,47],dtype=np.float32)
    col=base+(col-base)*mask[...,None]
    return np.ascontiguousarray(np.clip(col,0,255).astype(np.uint8))
video=ROOT/'assets/hero-thermal-loop.mp4'
p=subprocess.Popen([ffmpeg,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',str(video)],stdin=subprocess.PIPE)
for k in range(FRAMES): p.stdin.write(frame(k).tobytes())
p.stdin.close()
if p.wait(): raise RuntimeError('FFmpeg failed')
subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-y','-i',str(video),'-frames:v','1','-q:v','3',str(ROOT/'assets/hero-thermal-poster.jpg')],check=True)
print(video.stat().st_size, 'bytes')

