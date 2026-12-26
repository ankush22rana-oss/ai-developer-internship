# Task 14: Model Evaluation
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (accuracy_score, precision_score,
                             recall_score, confusion_matrix,
                             classification_report)

data = load_breast_cancer()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Class 0 = malignant (the positive class here), class 1 = benign
print("Accuracy :", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print("Precision:", round(precision_score(y_test, y_pred, pos_label=0) * 100, 2), "%")
print("Recall   :", round(recall_score(y_test, y_pred, pos_label=0) * 100, 2), "%")

cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)
print("True Positive :", cm[0][0])
print("False Negative:", cm[0][1])
print("False Positive:", cm[1][0])
print("True Negative :", cm[1][1])

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))
