import pandas as pd
import pytest
from ml_engine.model_training import prepare_data


def test_prepare_data():
    df = pd.DataFrame({
        "age": [22, 25, 30],
        "salary": [30000, 40000, 50000],
        "purchased": [0, 1, 1]
    })

    X, Y = prepare_data(df, "purchased")

    assert "purchased" not in X.columns
    assert list(Y) == [0, 1, 1]
    assert len(X) == len(Y)


def test_invalid_target_column():
    df = pd.DataFrame({
        "age": [22, 25, 30],
        "purchased": [0, 1, 1]
    })

    with pytest.raises(ValueError):
        prepare_data(df, "income")


def test_empty_dataset():
    df = pd.DataFrame()

    with pytest.raises(ValueError):
        prepare_data(df, "purchased")