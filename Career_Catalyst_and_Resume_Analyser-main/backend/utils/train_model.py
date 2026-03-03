import numpy as np
import joblib
from sklearn.ensemble import RandomForestRegressor

# ----------------------------
# Create Dummy Training Data
# ----------------------------

# Features:
# [semantic_score, matched_skills, missing_skills,
#  user_experience, required_experience, experience_penalty]

X = np.array([
    [85, 10, 2, 3, 2, 0],
    [70, 7, 5, 2, 3, 5],
    [90, 12, 1, 5, 3, 0],
    [60, 5, 8, 1, 3, 5],
    [75, 8, 3, 4, 4, 0],
    [50, 3, 10, 0, 2, 5],
    [95, 15, 0, 6, 4, 0],
    [65, 6, 6, 2, 3, 5]
])

# Target ATS Scores
y = np.array([88, 65, 92, 55, 78, 45, 96, 60])

# ----------------------------
# Train Model
# ----------------------------

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# ----------------------------
# Save Model
# ----------------------------

joblib.dump(model, "model/ats_model.pkl")

print("✅ Model trained and saved successfully!")