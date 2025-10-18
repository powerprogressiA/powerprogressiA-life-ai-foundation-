import numpy as np
from scipy.signal import butter, filtfilt

def bandpass_filter(signal, lowcut=0.5, highcut=40.0, fs=256, order=4):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b,a = butter(order, [low, high], btype='band')
    return filtfilt(b, a, signal)

def normalize(signal):
    arr = np.array(signal)
    return ((arr - arr.mean()) / (arr.std() + 1e-8)).tolist()

def preprocess_eeg(eeg, fs=256):
    filtered = bandpass_filter(np.array(eeg), lowcut=1.0, highcut=40.0, fs=fs)
    return normalize(filtered)
