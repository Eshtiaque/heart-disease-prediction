import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
import os


if not os.path.exists('model'):
    os.makedirs('model')


try:
    df = pd.read_csv('heart.csv')
    print("Data loaded successfully.")
except FileNotFoundError:
    print("Error: heart.csv not found. Please ensure the file is in the project root.")
    exit()


X = df.drop('target', axis=1)
y = df['target']

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=1000)
model.fit(X, y)

y_pred = model.predict(X)
accuracy = accuracy_score(y, y_pred)
print(f"Model Training Accuracy: {accuracy:.4f}")

model_path = 'model/heart_model.joblib'
joblib.dump(model, model_path)
print(f"Model saved successfully to {model_path}")