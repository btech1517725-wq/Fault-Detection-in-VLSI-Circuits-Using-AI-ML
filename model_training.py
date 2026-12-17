"""
Machine Learning Model Training Module

Project: Fault Detection in VLSI Circuits Using AI/ML

Algorithms:
1. Decision Tree
2. Random Forest
3. Support Vector Machine (SVM)

Note:
Training will begin after the verified simulation
dataset has been generated.
"""

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC


def initialize_models():

    models = {
        "Decision Tree": DecisionTreeClassifier(
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            random_state=42
        ),

        "SVM": SVC(
            kernel="linear"
        )
    }

    return models


if __name__ == "__main__":
    models = initialize_models()

    print("Machine Learning models initialized:")

    for name in models:
        print("-", name)

    print("\nGenerate and verify the simulation dataset")
    print("before starting model training.")
