import logging
import pickle
import os
import numpy as np
from zenml import pipeline, step
from typing import Tuple, Annotated
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

@step
def load_data() -> Tuple[
    Annotated[np.ndarray, "X_train"],
    Annotated[np.ndarray, "X_test"],
    Annotated[np.ndarray, "y_train"],
    Annotated[np.ndarray, "y_test"],
]:
    """Load iris dataset and split it into training and testing data."""
    logging.info("Loading iris dataset...")
    data = load_iris()
    logging.info("Splitting train and test data...")
    X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=42)
    return X_train, X_test, y_train, y_test


@step(enable_cache=False)
def train_model(
    X_train: Annotated[np.ndarray, "X_train"],
    y_train: Annotated[np.ndarray, "y_train"],
) -> RandomForestClassifier:
    """Train a Random Forest model on the training data"""
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    return model


@step(enable_cache=False)
def evaluate_model(
    model: RandomForestClassifier,
    X_test: Annotated[np.ndarray, "X_test"],
    y_test: Annotated[np.ndarray, "y_test"],
) -> None:
    """Evaluate the trained model on the test data"""
    logging.info("Evaluating the model...")
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    logging.info(f"Accuracy: {accuracy}")
    print(f"Accuracy: {accuracy}")
    os.makedirs("data", exist_ok=True)
    with open("data/model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Model saved!!!")


@pipeline(name="Sklearn Pipeline", enable_cache=False)
def training_pipeline() -> None:
    X_train, X_test, y_train, y_test = load_data()
    model = train_model(X_train, y_train)
    evaluate_model(model, X_test, y_test)


if __name__ == "__main__":
    training_pipeline()