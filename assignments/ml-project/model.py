from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score


def main() -> None:
    data = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.25, random_state=42
    )

    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    print('Accuracy:', accuracy_score(y_test, predictions))
    print('\nClassification report:')
    print(classification_report(y_test, predictions, target_names=data.target_names))


if __name__ == '__main__':
    main()
