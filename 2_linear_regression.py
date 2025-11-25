import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import numpy as np

# Load dataset
data = sns.load_dataset("tips")
print("Dataset Loaded Successfully")
print(data.head())

# Input and Output variables
X = data[["total_bill"]]   # independent variable
Y = data["tip"]            # dependent variable

# Train Linear Regression Model
model = LinearRegression()
model.fit(X, Y)

print("Training Completed!")
print("Slope (m):", model.coef_[0])
print("Intercept (c):", model.intercept_)

# Predict tip values
Y_pred = model.predict(X)
print("Predicted tip values (first 5):")
print(Y_pred[:5])

# Regression accuracy metrics
r2 = r2_score(Y, Y_pred)
mse = mean_squared_error(Y, Y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(Y, Y_pred)

print("Model Accuracy (R² Score):", r2)
print("Mean Squared Error (MSE):", mse)
print("Root Mean Squared Error (RMSE):", rmse)
print("Mean Absolute Error (MAE):", mae)

# Plotting
plt.scatter(X, Y)
plt.plot(X, Y_pred)
plt.title("Linear Regression: Total Bill vs Tip")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.show()
