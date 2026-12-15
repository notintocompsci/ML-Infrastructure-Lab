from pathlib import Path
from sklearn.model_selection import train_test_split

import pandas as pd

DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "Iris.csv"
)

df = pd.read_csv(DATA_PATH)

X = df.drop(columns=["Id", "Species"])
y = df["Species"]

print("Features:", list(X.columns))
print("X shape:", X.shape)
print("Number of labels:", len(y))
print("Samples per species:")
print(y.value_counts().sort_index())