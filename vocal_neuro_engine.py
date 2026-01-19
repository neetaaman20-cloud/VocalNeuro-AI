import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. Load Dataset directly from the official repository
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/parkinsons/parkinsons.data"
df = pd.read_csv(url)

# 2. Preprocessing
features = df.loc[:, df.columns != 'status'].values[:, 1:]
labels = df.loc[:, 'status'].values

# 3. Data Scaling (Standardize the vocal frequencies)
scaler = StandardScaler()
x = scaler.fit_transform(features)
y = labels

# 4. Split Data (80% Train, 20% Test)
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# 5. Initialize the VocalNeuro Engine (Random Forest)
# This model works 'out of the box' on Mac without extra libraries
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(x_train, y_train)

# 6. Evaluate performance
y_pred = model.predict(x_test)
accuracy = accuracy_score(y_test, y_pred) * 100

print(f"--- VocalNeuro AI: Diagnostic Report ---")
print(f"Engine Status: ONLINE (Random Forest Mode)")
print(f"Diagnostic Accuracy: {accuracy:.2f}%")