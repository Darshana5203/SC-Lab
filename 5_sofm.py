import numpy as np
import matplotlib.pyplot as plt
from tensorflow import keras
from keras.datasets import mnist
from sklearn.metrics import confusion_matrix
import seaborn as sns

# Load MNIST dataset
(x_train, y_train), (x_test, y_test) = mnist.load_data()
print("Dataset Loaded Successfully!")

# Normalize & Flatten images
x_train = x_train.reshape(len(x_train), 784) / 255
x_test = x_test.reshape(len(x_test), 784) / 255
print("Training Data Shape:", x_train.shape)
print("Testing Data Shape:", x_test.shape)

# Build the Model
model = keras.Sequential([
    keras.layers.Dense(10, input_shape=(784,), activation='softmax')
])

# Compile the Model
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# Train model
model.fit(x_train, y_train, epochs=5)

# Evaluate model
model.evaluate(x_test, y_test)
print("Model Evaluation Completed!")

# Predict on test data
y_pred = model.predict(x_test)
y_pred_classes = np.argmax(y_pred, axis=1)

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred_classes)

# Plot confusion matrix
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - Handwritten Digit Recognition")
plt.show()

# Function to predict a handwritten digit
def predict_digit(index):
    img = x_test[index].reshape(28, 28)
    plt.imshow(img, cmap='gray')
    plt.title(f"Actual Label: {y_test[index]}")
    plt.show()

    img_flat = img.reshape(1, 784)
    pred = model.predict(img_flat)
    pred_class = np.argmax(pred)
    print("Predicted Label:", pred_class)

# Example
predict_digit(7)
