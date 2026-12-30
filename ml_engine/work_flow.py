from ml_engine import preprocessing
from ml_engine import data_cleaning
from ml_engine import model_training


def run_ml_workflow(df):
    # Separate X and Y
    X, Y = model_training.prepare_data(
        cleaned_df,
        "income"
    )

    # Step 3: Split dataset
    X_train, X_test, y_train, y_test = (
        model_training.split_data(X, Y)
    )

    # Step 4: Train models
    lr_model = model_training.train_logistic_regression(
        X_train, y_train
    )

    dt_model = model_training.train_decision_tree(
        X_train, y_train
    )

    rf_model = model_training.train_random_forest(
        X_train, y_train
    )

    svm_model, scaler = model_training.train_svm(
        X_train, y_train
    )

    return cleaned_df, lr_model, dt_model, rf_model, svm_model