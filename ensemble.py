# import numpy as np
# from train_model import rf, xgb
# from defense import model_defense
# from data_preprocessing import X_test, y_test

# def ensemble_predict(X):
#     p1 = rf.predict_proba(X)[:,1]
#     p2 = xgb.predict_proba(X)[:,1]
#     p3 = model_defense.predict(X).flatten()

#     avg = (p1 + p2 + p3) / 3
#     return (avg > 0.5).astype(int)

# pred = ensemble_predict(X_test)
# accuracy = (pred == y_test).mean()

# print("Final IDS Accuracy:", accuracy)

import numpy as np
from train_model import rf, xgb
from defense import model_defense
from data_preprocessing import X_test, y_test

def ensemble_predict(X):
    p1 = rf.predict_proba(X)[:,1]
    p2 = xgb.predict_proba(X)[:,1]
    p3 = model_defense.predict(X).flatten()

    # Weighted ensemble
    final = 0.2*p1 + 0.4*p2 + 0.4*p3
    return (final > 0.5).astype(int)

pred = ensemble_predict(X_test)
accuracy = (pred == y_test).mean()

print("Final IDS Accuracy:", accuracy)