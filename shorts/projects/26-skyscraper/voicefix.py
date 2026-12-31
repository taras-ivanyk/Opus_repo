"""The word 'ropes' (17.53-17.69 s) is by far the loudest syllable; the limiter squeezed it and the music with it. 5 dB less, with soft edges. Works on voice_raw.wav, the untouched output of tts.py."""
import wave,numpy as np,os,shutil
if not os.path.exists('voice_raw.wav'):shutil.copy('voice.wav','voice_raw.wav')
w=wave.open('voice_raw.wav');sr=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),'i2').astype('f4');w.close();t=np.arange(len(x))/sr
g=1-(1-10**(-5/20))*np.clip(np.minimum((t-17.52)/.025,(17.70-t)/.03),0,1);y=(x*g).astype('i2')
w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(y.tobytes());w.close()
e=[abs(y[int(a*sr):int((a+.25)*sr)]).max() for a in np.arange(0,len(y)/sr-.25,.25)];i=np.argsort(e)[::-1][:6];print('loudest quarters now',[(round(float(k)*.25,2),round(20*np.log10(e[k]/32767),1)) for k in i])
