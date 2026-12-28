from ml_engine import data_cleaning
from sklearn.model_selection import train_test_split
from sklearn.linear_moel import LogisticRegression 

#separating X and Y in the dataset
def prepare_data(dataset,target_column):
    X=dataset.drop(columns=["target_column"])
    Y=dataset["target_column"]
    return X,Y

def split_data(X,Y):
    X_train,X_test,y_train,y_test=train_test_split(
        X,Y,test_size=0.2,random_state=42,
        stratify=Y
    )

from sklearn.linear_model import LogisticRegression

def train_logistic_regression(X_train, y_train):

    model = LogisticRegression(max_iter=1000)

    model.fit(X_train, y_train)

    return model

