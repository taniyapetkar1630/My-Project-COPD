import os
import librosa
import numpy as np
import pandas as pd
import scipy.signal as signal
from sklearn.preprocessing import StandardScaler, LabelEncoder
from tqdm import tqdm

# =====================================================
# PATH CONFIGURATION (FIXED FOR YOUR PROJECT STRUCTURE)
# =====================================================
AUDIO_FOLDER = r"Respiratory_Sound_Database\Respiratory_Sound_Database\audio.wav"
OUTPUT_CSV = "copd_preprocessed_features.csv"

SAMPLE_RATE = 22050
LOW_FREQ = 100
HIGH_FREQ = 2000
N_MFCC = 40


# =====================================================
# CHECK AUDIO FOLDER
# =====================================================
if not os.path.exists(AUDIO_FOLDER):
    raise FileNotFoundError(f"Audio folder not found: {AUDIO_FOLDER}")


# =====================================================
# BANDPASS FILTER (NOISE REMOVAL)
# =====================================================
def bandpass_filter(y, sr, low=LOW_FREQ, high=HIGH_FREQ):
    nyquist = 0.5 * sr
    low = low / nyquist
    high = high / nyquist
    b, a = signal.butter(4, [low, high], btype="band")
    return signal.lfilter(b, a, y)


# =====================================================
# FEATURE EXTRACTION
# =====================================================
def extract_features(y, sr):
    features = []

    # MFCCs
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=N_MFCC)
    features.extend(np.mean(mfcc, axis=1))

    # Chroma
    chroma = librosa.feature.chroma_stft(y=y, sr=sr)
    features.extend(np.mean(chroma, axis=1))

    # Spectral Centroid
    centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
    features.append(np.mean(centroid))

    # Zero Crossing Rate
    zcr = librosa.feature.zero_crossing_rate(y)
    features.append(np.mean(zcr))

    return np.array(features)


# =====================================================
# MAIN PREPROCESSING PIPELINE
# =====================================================
def main():
    X = []
    y_labels = []

    print("🔄 Starting preprocessing...")

    for file in tqdm(os.listdir(AUDIO_FOLDER)):
        if file.lower().endswith(".wav"):
            file_path = os.path.join(AUDIO_FOLDER, file)

            try:
                # Load audio
                y_audio, sr = librosa.load(
                    file_path,
                    sr=SAMPLE_RATE,
                    mono=True
                )

                # Noise removal
                y_audio = bandpass_filter(y_audio, sr)

                # Silence removal
                y_audio, _ = librosa.effects.trim(y_audio, top_db=20)

                # Feature extraction
                features = extract_features(y_audio, sr)
                X.append(features)

                # LABEL ASSIGNMENT
                # (TEMPORARY RULE – CHANGE IF USING METADATA CSV)
                if "copd" in file.lower():
                    y_labels.append("COPD")
                else:
                    y_labels.append("Healthy")

            except Exception as e:
                print(f"❌ Error processing {file}: {e}")

    # Convert to arrays
    X = np.array(X)
    y_labels = np.array(y_labels)

    # Encode labels
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y_labels)

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Save to CSV
    df = pd.DataFrame(X_scaled)
    df["label"] = y_encoded
    df.to_csv(OUTPUT_CSV, index=False)

    print("\n✅ Preprocessing completed successfully!")
    print(f"📁 Features saved to: {OUTPUT_CSV}")
    print("📌 Label Mapping:")
    for i, label in enumerate(label_encoder.classes_):
        print(f"   {i} → {label}")


# =====================================================
# RUN SCRIPT
# =====================================================
if __name__ == "__main__":
    main()
