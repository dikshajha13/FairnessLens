from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression 
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.metrics import confusion_matrix

#separating X and Y in the dataset
def prepare_data(dataset,target_column):

    if dataset.empty:
        raise ValueError("Cannot prepare data from an empty dataset.")

    if target_column not in dataset.columns:
        raise ValueError(f"Target column '{target_column}' not found in dataset.")

    X=dataset.drop(columns=[target_column])
    Y=dataset[target_column]
    return X,Y

def split_data(X,Y):
    X_train,X_test,y_train,y_test=train_test_split(
        X,Y,test_size=0.2,random_state=42,
        stratify=Y
    )
    return X_train,X_test,y_train,y_test 

def train_logistic_regression(X_train, y_train):

    model = LogisticRegression(max_iter=1000)

    model.fit(X_train, y_train)

    return model

def train_decision_tree(X_train, y_train):

    model = DecisionTreeClassifier(
        random_state=42
    )

    model.fit(X_train, y_train)

    return model

def train_random_forest(X_train, y_train):

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    return model

def train_svm(X_train, y_train):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)

    model = SVC(kernel="rbf", C=1.0, gamma="scale", random_state=42)
    
    model.fit(X_train_scaled, y_train)
    return model , scaler

# Evaluate classification model
def evaluate_model(Y_test, Y_pred):
    if len(Y_test) != len(Y_pred):
        raise ValueError("Actual and predicted values must have the same length."). #handling invalid values 

    accuracy = accuracy_score(Y_test, Y_pred)
    precision = precision_score(Y_test, Y_pred, average="weighted", zero_division=0)
    recall = recall_score(Y_test, Y_pred, average="weighted", zero_division=0)
    f1 = f1_score(Y_test, Y_pred, average="weighted", zero_division=0)
    cm = confusion_matrix(Y_test, Y_pred)
    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "confusion_matrix": cm.tolist()
    }

    

