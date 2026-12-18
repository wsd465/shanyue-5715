"""SHANYUE · two original stems and calibrated master. Python 3 and NumPy."""
from pathlib import Path
import numpy as np,wave,sys
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
sr=48000;N=60*sr;rng=np.random.default_rng(561)
score,fx=[np.zeros((N,2),dtype=np.float64) for _ in range(2)]
def timebase(n):return np.arange(round(n*sr))/sr
def place(track,at,x,pan=.5):
 i=round(at*sr);k=min(N-i,len(x))
 if k>0:track[i:i+k]+=x[:k,None]*np.sqrt(np.array([1-pan,pan]))
def bell(at,midi,amp,pan,long=False):
 t=timebase(8 if long else 4.5);fund=440*2**((midi-69)/12)
 harmonics=[(1,1,.62),(2.001,.23,1.12),(3.008,.09,2.55),(4.02,.062,3.51),(6.24,.04,4.05)]
 x=sum(a*np.exp(-t*d*(.53 if long else 1))*np.sin(2*np.pi*fund*h*t+.006*np.sin(15*t)) for h,a,d in harmonics)
 x*=amp*(1-np.exp(-t*(13 if long else 127)))*np.minimum(1,(t[-1]-t)*1.8)
 place(score,at,x,pan)
 for delay,g in [(.234,.103),(.487,.065),(.973,.027)]:place(score,at+delay,x*g,1-pan)
def veil(at,midi,dur,amp,pan):
 t=timebase(dur);f=440*2**((midi-69)/12);env=np.sin(np.pi*t/dur)**1.65
 x=amp*env*sum(np.sin(2*np.pi*f*k*t+.23*np.sin(2*np.pi*.28*t))*a for k,a in [(1,.52),(1.003,.32),(2.001,.16)])
 place(score,at,x,pan)
def air(at,dur,level,pan):
 t=timebase(dur);v=np.cumsum(rng.normal(size=len(t)))
 def low(n):return (v-np.roll(v,n))/np.sqrt(n)
 x=(low(68)-low(280)*.52+.16*low(15))*level*np.sin(np.pi*t/dur)**2
 place(fx,at,x,pan)
def tap(at,tone,power):
 t=timebase(.23);x=(np.exp(-t*125)*rng.normal(size=t.size)*.3+sum(a*np.exp(-t*b)*np.sin(t*f*2*np.pi*tone) for f,a,b in [(268,1,68),(942,.84,110),(1837,.26,160),(4075,.22,174)]))
 place(fx,at,x*power*(1-np.exp(-t*2800)),.55)
# Six ten-second phrases, D pentatonic
parts=[
 (38,57,[62,69,73,76,69,64,57]),(35,54,[66,69,73,78,76,73,69]),
 (31,50,[62,66,69,76,74,69,66]),(33,52,[64,69,71,73,69,64,59]),
 (35,54,[62,66,71,78,81,78,73]),(38,57,[69,66,62,64,69,62,50])]
for j,(lo,hi,mel) in enumerate(parts):
 start=j*10;veil(start,lo+12,10.9,.076,.21);veil(start+.27,hi,10.2,.052,.74)
 for k,delta in enumerate([.08,5.05]):
  bell(start+delta,lo+12*k,.115-.032*k,.47,True);bell(start+delta+.49,hi,.059,.62,True)
 for i,(m,offset) in enumerate(zip(mel,[.33,1.56,2.8,3.44,5.81,7.07,8.31])):
  if j==3 and i==3:continue
  bell(start+offset,m,[.081,.054,.047,.03,.065,.049,.036][i],.38+.24*(i%2))
 air(start+1.95,6,.0024,.57)
for at,dur,power in [(2.9,3.9,.007),(10.2,2.2,.004),(16,3.2,.005),(22,4.1,.0025),(29.3,1.8,.004),(40,4.5,.007),(43.7,5.7,.012),(49.7,4.5,.011),(54.5,3.4,.005)]:
 air(at,dur,power,.23);air(at+.26,dur,power*.85,.77)
tap(.18,.71,.049);tap(30+116/24,.85,.23);tap(30+130/24,1.24,.14);tap(57.91,.59,.083)
fade=np.minimum(1,np.minimum(np.arange(N)/(sr*.09),np.arange(N)[::-1]/(sr*1.8)))[:,None]
gain=.84/np.max(abs((score+fx)*fade))
a,b=[np.round(y*fade*gain*32767).astype(np.int32) for y in [score,fx]]
for name,x in [('Score',a),('Foley',b),('Mix',a+b)]:
 assert np.max(np.abs(x))<32767
 with wave.open(str(out/(name+'.wav')),'wb') as f:
  f.setparams((2,2,sr,N,'NONE','NONE'));f.writeframes(x.astype('<i2').tobytes())
 print(name,len(x),np.max(abs(x)),np.sqrt(np.mean(x.astype(float)**2)),flush=True)
