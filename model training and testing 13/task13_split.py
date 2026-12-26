# Task 13: Model Training and Testing
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X, y = iris.data, iris.target
print("Total samples:", len(X))

# Split the dataset: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y)
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# Train on training data only
model = DecisionTreeClassifier(random_state=1)
model.fit(X_train, y_train)

print("\nTraining accuracy:", round(model.score(X_train, y_train) * 100, 2), "%")
print("Testing accuracy:", round(model.score(X_test, y_test) * 100, 2), "%")

# Compare different split sizes
print("\nTest size  Train  Test  Accuracy")
for size in [0.2, 0.3, 0.4]:
    a, b, c, d = train_test_split(X, y, test_size=size, random_state=1, stratify=y)
    model.fit(a, c)
    print(size, "      ", len(a), "  ", len(b), "  ", round(model.score(b, d) * 100, 2), "%")
