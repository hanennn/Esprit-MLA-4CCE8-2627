from sklearn.metrics import (accuracy_score,
                             precision_score,
                             recall_score,
                             f1_score,
                             roc_auc_score,
                             average_precision_score)
from sklearn.preprocessing import label_binarize
from sklearn.model_selection import GridSearchCV


def TrainAndEvaluate(model, X_train, X_test, Y_train, Y_test):
    model.fit(X_train, Y_train)
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)
    Y_test_binary = label_binarize(
        Y_test,
        classes=model.classes_
    )

    results = {
        "accuracy": accuracy_score(Y_test, y_pred),
        "precision": precision_score(Y_test, y_pred, average="macro", zero_division=0),
        "recall": recall_score(Y_test, y_pred, average="macro", zero_division=0),
        "f1": f1_score(Y_test, y_pred, average="macro", zero_division=0),
        "roc_auc": roc_auc_score(Y_test, y_prob, multi_class="ovr", average="macro"),
        "average_precision": average_precision_score(Y_test_binary, y_prob, average="macro")
    }
    return results

def TuneAndEvaluate(model, param_grid, X_train, X_test, Y_train, Y_test):
    grid_search = GridSearchCV(
        estimator=model,
        param_grid=param_grid,
        cv=5,
        scoring='f1_macro',
        n_jobs=2,
        refit=True
    )
    grid_search.fit(X_train, Y_train)

    OptimizedModel = grid_search.best_estimator_
    y_pred = OptimizedModel.predict(X_test)
    y_prob = OptimizedModel.predict_proba(X_test)

    Y_test_binary = label_binarize(
        Y_test,
        classes=OptimizedModel.classes_
    )

    results = {
        "accuracy": accuracy_score(Y_test, y_pred),
        "precision": precision_score(Y_test, y_pred, average="macro", zero_division=0),
        "recall": recall_score(Y_test, y_pred, average="macro", zero_division=0),
        "f1": f1_score(Y_test, y_pred, average="macro", zero_division=0),
        "roc_auc": roc_auc_score(Y_test, y_prob, multi_class="ovr", average="macro"),
        "average_precision": average_precision_score(Y_test_binary, y_prob, average="macro")
    }

    return results