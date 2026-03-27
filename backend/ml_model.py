from sklearn.tree import DecisionTreeClassifier
import numpy as np

X = [
    [25, 50000, 20000],
    [45, 80000, 60000],
    [30, 60000, 30000]
]

y = ["Aggressive", "Conservative", "Moderate"]

model = DecisionTreeClassifier()
model.fit(X, y)

def predict_risk(age, income, savings):
    return model.predict([[age, income, savings]])[0]