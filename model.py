import numpy as np
from sklearn.linear_model import LinearRegression

# Sample training data
experience = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)

salary = np.array([
    15000, 20000, 25000, 30000, 35000,
    40000, 45000, 50000, 55000, 60000, 65000
])

# Train the model
model = LinearRegression()
model.fit(experience, salary)

def predict_salary(years):
    prediction = model.predict([[years]])
    return round(prediction[0], 2)