import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier

TARGET = "diabetes"
TREES = [100, 200]
RUNS = 1


def main() -> None:
    train, test = load_data()

    for trees in TREES:
        print(f"{trees} деревьев")
        e = experiment(train, test, trees, RUNS).to_string(index=False, col_space=20)
        print(e)
        print()


def decision_trees(
    x_train: pd.DataFrame,
    y_train: pd.Series,
    x_test: pd.DataFrame,
    y_test: pd.Series,
    trees: int,
    runs: int,
) -> list[float]:
    scores = []

    for run in range(runs):
        votes = np.zeros(len(y_test), dtype=int)

        for tree in range(trees):
            seed = run * trees + tree

            model = DecisionTreeClassifier(random_state=seed)
            model.fit(x_train, y_train)
            votes += model.predict(x_test)

        scores.append(evaluate_votes(votes, trees, y_test))

    return scores


def bootstrap(
    train: pd.DataFrame,
    x_test: pd.DataFrame,
    y_test: pd.Series,
    trees: int,
    runs: int,
) -> list[float]:
    scores = []

    for run in range(runs):
        votes = np.zeros(len(y_test), dtype=int)

        for tree in range(trees):
            seed = run * trees + tree

            sample = train.sample(
                n=len(train),
                replace=True,
                random_state=seed,
            )

            x_sample = sample.drop(columns=[TARGET])
            y_sample = sample[TARGET]

            model = DecisionTreeClassifier(random_state=seed)
            model.fit(x_sample, y_sample)
            votes += model.predict(x_test)

        scores.append(evaluate_votes(votes, trees, y_test))

    return scores


def random_features(
    x_train: pd.DataFrame,
    y_train: pd.Series,
    x_test: pd.DataFrame,
    y_test: pd.Series,
    trees: int,
    runs: int,
) -> list[float]:
    scores = []

    for run in range(runs):
        votes = np.zeros(len(y_test), dtype=int)

        for tree in range(trees):
            seed = run * trees + tree

            model = DecisionTreeClassifier(max_features=3, random_state=seed)
            model.fit(x_train, y_train)
            votes += model.predict(x_test)

        scores.append(evaluate_votes(votes, trees, y_test))

    return scores


def random_forest(
    x_train: pd.DataFrame,
    y_train: pd.Series,
    x_test: pd.DataFrame,
    y_test: pd.Series,
    trees: int,
    runs: int,
) -> list[float]:
    scores = []

    for run in range(runs):
        model = RandomForestClassifier(n_estimators=trees, random_state=run)
        model.fit(x_train, y_train)

        predictions = model.predict(x_test)
        scores.append(accuracy_score(y_test, predictions))

    return scores


def experiment(
    train: pd.DataFrame,
    test: pd.DataFrame,
    trees: int,
    runs: int,
) -> pd.DataFrame:
    x_train, y_train, x_test, y_test = split_data(train, test)

    results: list[dict[str, float | str]] = []

    add_result(
        results,
        "Решающие деревья",
        decision_trees(x_train, y_train, x_test, y_test, trees, runs),
    )

    add_result(
        results,
        "Bootstrap",
        bootstrap(train, x_test, y_test, trees, runs),
    )

    add_result(
        results,
        "Случайные признаки",
        random_features(x_train, y_train, x_test, y_test, trees, runs),
    )

    add_result(
        results,
        "Random Forest",
        random_forest(x_train, y_train, x_test, y_test, trees, runs),
    )

    df = pd.DataFrame(results)
    df["Точность"] = df["Точность"].map(lambda value: f"{value:.1%}")
    df["Разброс"] = df["Разброс"].map(lambda value: f"± {value:.1%}")

    return df


def evaluate_votes(
    votes: np.ndarray,
    trees: int,
    y_test: pd.Series,
) -> float:
    predictions = (votes >= trees / 2).astype(int)
    return accuracy_score(y_test, predictions)


def add_result(
    results: list[dict[str, float | str]],
    method: str,
    scores: list[float],
) -> None:
    results.append(
        {
            "Метод": method,
            "Точность": np.mean(scores),
            "Разброс": np.std(scores),
        }
    )


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    train = pd.read_csv("data/train.csv")
    test = pd.read_csv("data/test.csv")
    return train, test


def split_data(
    train: pd.DataFrame,
    test: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.Series, pd.DataFrame, pd.Series]:
    x_train = train.drop(columns=[TARGET])
    y_train = train[TARGET]
    x_test = test.drop(columns=[TARGET])
    y_test = test[TARGET]
    return x_train, y_train, x_test, y_test


if __name__ == "__main__":
    main()
