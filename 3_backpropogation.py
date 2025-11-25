import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# Load dataset
data = sns.load_dataset("tips")
print(data.head())

# Input and Output variables
X = data[["total_bill"]].values   # Independent variable
Y = data["tip"].values            # Dependent variable

# MLP Regressor Model
model = MLPRegressor(
    hidden_layer_sizes=(8,),
    activation='relu',
    solver='adam',
    learning_rate_init=0.01,
    max_iter=2000
)

# Train model
model.fit(X, Y)
print("Training Completed!")

# Predictions
Y_pred = model.predict(X)

# Performance metrics
mse = mean_squared_error(Y, Y_pred)
r2 = r2_score(Y, Y_pred)

print("Mean Squared Error:", mse)
print("R² Score:", r2)

# Plot outputs
plt.scatter(X, Y, label="Actual Data")
plt.plot(X, Y_pred, label="Predicted")
plt.title("Backpropagation Neural Network - Tips Prediction")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.legend()
plt.show()
