import pandas as pd
import os

# ===============================
# PATHS
# ===============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FEATURES_CSV = os.path.join(BASE_DIR, "features.csv")
LABELS_CSV = os.path.join(BASE_DIR, "labels.csv")
DIAGNOSIS_CSV = os.path.join(BASE_DIR, "patient_diagnosis.csv")
OUTPUT_CSV = os.path.join(BASE_DIR, "copd_binary_features.csv")

# ===============================
# LOAD DATA
# ===============================
print("📥 Loading features...")
features_df = pd.read_csv(FEATURES_CSV)

print("📥 Loading labels...")
labels_df = pd.read_csv(LABELS_CSV)

print("📥 Loading diagnosis...")
diagnosis_df = pd.read_csv(DIAGNOSIS_CSV)

# ===============================
# STANDARDIZE labels.csv
# ===============================
labels_df.rename(
    columns={labels_df.columns[0]: "filename"},
    inplace=True
)

# ===============================
# EXTRACT patient_id SAFELY
# ===============================
labels_df["patient_id"] = (
    labels_df["filename"]
    .astype(str)
    .str.extract(r"^(\d+)")
)

labels_df = labels_df.dropna(subset=["patient_id"])
labels_df["patient_id"] = labels_df["patient_id"].astype(int)

# ===============================
# STANDARDIZE diagnosis columns
# ===============================
# ACTUAL columns are: Patient_number, Diagnosis

diagnosis_df.rename(
    columns={
        "Patient_number": "patient_id",
        "Diagnosis": "disease"
    },
    inplace=True
)

# ===============================
# MAP DISEASE → BINARY LABEL
# ===============================
label_map = {
    "COPD": 1,
    "Healthy": 0
}

diagnosis_df["label"] = diagnosis_df["disease"].map(label_map)

# Keep only COPD & Healthy
diagnosis_df = diagnosis_df.dropna(subset=["label"])
diagnosis_df["label"] = diagnosis_df["label"].astype(int)

# ===============================
# MERGE labels + diagnosis
# ===============================
labels_df = labels_df.merge(
    diagnosis_df[["patient_id", "label"]],
    on="patient_id",
    how="inner"
)

# ===============================
# MERGE features + labels
# (row-wise alignment)
# ===============================
merged_df = pd.concat(
    [
        features_df.reset_index(drop=True),
        labels_df["label"].reset_index(drop=True)
    ],
    axis=1
)

# ===============================
# SAVE
# ===============================
merged_df.to_csv(OUTPUT_CSV, index=False)

print("✅ SUCCESS!")
print("📁 Saved as: copd_binary_features.csv")
print("\n📊 Label distribution:")
print(merged_df["label"].value_counts())
