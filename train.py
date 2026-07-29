import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score
from sklearn.model_selection import train_test_split


data = pd.read_csv("data/scoring.csv")

X = data.drop(columns=["default"]).values
y = data["default"].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
print(X_train.shape, X_test.shape)
print(y_train.shape, y_test.shape)

model = LogisticRegression(class_weight="balanced")
model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

# y_pred = model.predict(X_test)
# precision = precision_score(y_test, y_pred)
# recall = recall_score(y_test, y_pred)

# The current metrics are modest.
# print(f"Declined: {y_pred.mean() * 100:.0f}%")  # 55%
# print(f"Precision: {precision * 100:.0f}%")  # 14%
# print(f"Recall: {recall * 100:.0f}%")  # 68%
