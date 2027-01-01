"""voice.wav = voice_raw.wav without the two wind sentences (56.55 to 63.1333 s out: 158 pictures, cut in silence)"""
import wave
w=wave.open('voice_raw.wav');sr=w.getframerate();b=w.readframes(w.getnframes());o=wave.open('voice.wav','w');o.setparams(w.getparams());o.writeframes(b[:int(56.48*sr)*2]+bytes(2*int(round((56.55-56.48+63.2-(56.55+158/24))*sr)))+b[int(63.2*sr)*2:]);o.close()
