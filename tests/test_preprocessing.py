import pandas as pd

from ml_engine.preprocessing import missing_value


def test_missing_value():

    df = pd.DataFrame({
        "Age": [20, 25, None, 30],
        "Salary": [None, 40000, 50000, None]
    })

    result = missing_value(df)

    assert result["Age"] == 1
    assert result["Salary"] == 2


import pandas as pd
import pytest

from ml_engine.preprocessing import (
    dataset_info,
    duplicate_values,
    find_outliers,
    mean_median_mode,
    summary,
    unique_values
)


def test_dataset_info():

    df = pd.DataFrame({
        "Age": [20, 25, 30],
        "Salary": [30000, 40000, 50000]
    })

    result = dataset_info(df)

    assert result["Rows"] == 3
    assert result["Columns"] == 2
    assert result["Shape"] == (3, 2)


def test_duplicate_values():

    df = pd.DataFrame({
        "Age": [20, 25, 20],
        "Salary": [30000, 40000, 30000]
    })

    result = duplicate_values(df)

    assert result == 1


def test_find_outliers():

    series = pd.Series([10, 11, 12, 12, 12, 13, 100])

    result = find_outliers(series)

    assert result.iloc[-1] == True
    assert result.sum() == 1


def test_find_outliers_with_missing_values():

    series = pd.Series([10, 11, 12, None, 13, 100])

    result = find_outliers(series)

    assert result.iloc[-1] == True
    assert result.iloc[3] == False


def test_find_outliers_non_numeric():

    series = pd.Series(["A", "B", "C"])

    with pytest.raises(TypeError):
        find_outliers(series)


def test_mean_median_mode():

    series = pd.Series([1, 2, 2, 3, 3])

    mean, median, modes = mean_median_mode(series)

    assert mean == 2.2
    assert median == 2
    assert modes == [2, 3]


def test_summary():

    series = pd.Series([1, 2, 3, 4])

    result = summary(series)

    assert result["min"] == 1
    assert result["max"] == 4
    assert result["std_dev"] == pytest.approx(1.29099, rel=1e-4)
    assert result["variance"] == pytest.approx(1.66667, rel=1e-4)


def test_unique_values():

    df = pd.DataFrame({
        "Gender": ["Male", "Female", "Male"],
        "Age": [20, 25, 20]
    })

    result = unique_values(df)

    assert result["Gender"].tolist() == ["Male", "Female"]
    assert result["Age"].tolist() == [20, 25]

