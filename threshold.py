from sklearn.metrics import confusion_matrix, precision_score, recall_score

# probability of High Risk (class 1) for each test gear
proba = model_logReg.predict_proba(x_test)[:, 1]

print("Threshold  Recall  Precision  Missed_HighRisk  False_Alarms")
for t in [0.5, 0.4, 0.3, 0.2]:
    pred = (proba >= t).astype(int)          # flag as High Risk if probability >= threshold
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"{t:<10} {recall_score(y_test, pred):.3f}   {precision_score(y_test, pred):.3f}      {fn:<16} {fp}")