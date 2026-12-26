# Task 12: Iris Flower Classification
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# 1. Load data
iris = load_iris()
X = iris.data      # features
y = iris.target    # labels
print("Total flowers:", len(X))
print("Features:", iris.feature_names)
print("Classes:", ", ".join(iris.target_names))

# 2. Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
print("\nTraining:", len(X_train), "Testing:", len(X_test))

# 3. Train the model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# 4. Test the model
accuracy = model.score(X_test, y_test)
print("Accuracy:", round(accuracy * 100, 2), "%")

# 5. Predict a new flower
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("\nNew flower:", new_flower[0])
print("Predicted species:", iris.target_names[prediction[0]])
