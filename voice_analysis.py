import numpy as np
import sounddevice as sd
import librosa

def record_audio(duration=3, fs=22050):
    print("Recording...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    return audio.flatten(), fs

def analyze_voice():
    audio, fs = record_audio()
    
    # Extract features
    mfccs = librosa.feature.mfcc(y=audio, sr=fs, n_mfcc=13)
    energy = np.mean(librosa.feature.rms(y=audio))
    
    # Simple stress rule
    if energy > 0.02:
        return "stressed"
    else:
        return "calm"