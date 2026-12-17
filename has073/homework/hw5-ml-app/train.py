import joblib
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([
    [1.0, 40.0, 5.0],
    [2.0, 50.0, 6.0],
    [3.0, 60.0, 6.5],
    [4.0, 70.0, 7.0],
    [5.0, 75.0, 7.5],
    [6.0, 80.0, 8.0],
    [7.0, 85.0, 8.0],
    [8.0, 90.0, 8.5],
    [9.0, 95.0, 9.0],
    [10.0, 98.0, 9.0],
])
y = np.array([45.0, 52.0, 60.0, 68.0, 74.0, 80.0, 85.0, 90.0, 95.0, 99.0])

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model.joblib")
