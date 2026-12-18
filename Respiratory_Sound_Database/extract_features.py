import os
import librosa
import numpy as np
import pandas as pd

AUDIO_DIR = r"C:\Users\taniy\OneDrive\Desktop\COPD PROJECT\Respiratory_Sound_Database\audio_files"
FEATURES_CSV = r"C:\Users\taniy\OneDrive\Desktop\COPD PROJECT\Respiratory_Sound_Database\features.csv"
LABELS_CSV   = r"C:\Users\taniy\OneDrive\Desktop\COPD PROJECT\Respiratory_Sound_Database\labels.csv"

def extract_mfcc(file_path, n_mfcc=40):
    try:
        audio, sr = librosa.load(file_path, sr=None)
        mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=n_mfcc)
        mfcc_mean = np.mean(mfcc.T, axis=0)
        return mfcc_mean
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return None

features = []
labels = []

print("🔍 Scanning audio files...")

for file in os.listdir(AUDIO_DIR):
    if file.endswith(".wav"):
        file_path = os.path.join(AUDIO_DIR, file)

        print(f"➡ Extracting: {file}")

        # 1) Extract MFCC features
        mfcc_feat = extract_mfcc(file_path)

        if mfcc_feat is None:
            continue

        # 2) Extract label from file name (e.g., 101_1b1_Al_sc)
        label = file.split("_")[2]  # example: Al or Ar or Ll etc.

        features.append(mfcc_feat)
        labels.append(label)

print("✅ Extraction complete.")
print(f"Total samples extracted: {len(features)}")

# Save features
df_features = pd.DataFrame(features)
df_features.to_csv(FEATURES_CSV, index=False)
print(f"📁 Saved features to: {FEATURES_CSV}")

# Save labels
df_labels = pd.DataFrame(labels, columns=["label"])
df_labels.to_csv(LABELS_CSV, index=False)
print(f"📁 Saved labels to: {LABELS_CSV}")

print("🎉 DONE — You can now train your model!")
