import numpy as np
from ensemble import ensemble_predict
from data_preprocessing import X_test, y_test
from attack import X_test_adv

print("\n--- FINAL IDS TESTING ---")

# 1. Normal Traffic Test
pred_normal = ensemble_predict(X_test)
acc_normal = (pred_normal == y_test).mean()
print("Normal Traffic Accuracy:", acc_normal)

# 2. FGSM Attack Test
pred_attack = ensemble_predict(X_test_adv)
attack_detect_rate = pred_attack.mean()
print("FGSM Attack Detection Rate:", attack_detect_rate)

# 3. Unknown Traffic Test
unknown_data = np.random.rand(len(X_test), X_test.shape[1])
pred_unknown = ensemble_predict(unknown_data)
unknown_detect_rate = pred_unknown.mean()
print("Unknown Traffic Detection Rate:", unknown_detect_rate)