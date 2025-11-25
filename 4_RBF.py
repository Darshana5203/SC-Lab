import numpy as np
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# Load dataset
data = sns.load_dataset("tips")
print(data.head())

# Prepare data
X = data[["total_bill"]].values
y = data["tip"].values

# Gaussian RBF function
def rbf(x, c, s):
    return np.exp(-np.linalg.norm(x - c)**2 / (2 * s**2))

# Select centers using KMeans
kmeans = KMeans(n_clusters=10).fit(X)
centers = kmeans.cluster_centers_

# Manually set sigma (spread)
sigma = np.std(X)   # standard deviation as spread

# Build R matrix
R = np.zeros((len(X), len(centers)))
for i in range(len(X)):
    for j in range(len(centers)):
        R[i, j] = rbf(X[i], centers[j], sigma)

# Compute weights using pseudo-inverse
W = np.dot(np.linalg.pinv(R), y)

# Prediction function
def rbf_network(X, centers, sigma, W):
    R = np.zeros((len(X), len(centers)))
    for i in range(len(X)):
        for j in range(len(centers)):
            R[i, j] = rbf(X[i], centers[j], sigma)
    return np.dot(R, W)

# Predict output
y_pred = rbf_network(X, centers, sigma, W)

# Print evaluation metrics
print("MSE:", mean_squared_error(y, y_pred))
print("R2 Score:", r2_score(y, y_pred))
print("RBF Network Training Completed!")

# Plot results
plt.scatter(X, y, label="Actual", s=25)
plt.scatter(X, y_pred, label="Predicted", s=25)
plt.title("RBF Network - Actual vs Predicted")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.legend()
plt.show()
