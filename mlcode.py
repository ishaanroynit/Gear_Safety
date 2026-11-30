import pandas as pd
import openpyxl
import numpy as np
# Import data
data = pd.read_excel("train.xlsx")
data_test = pd.read_excel("test.xlsx")


# convert data using numpy

data_Array = (np.asarray(data , dtype=float))
# Test_array = np.log(np.asarray(data_test, dtype = float))
# print(data_Array)
# print(Test_array)





# split features and label
x = np.log(data_Array[:,:7])
# print(x)
y = data_Array[:,-1]
# print(y)

# split data
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test = train_test_split(x,y, test_size= 0.2,random_state= 42, stratify=y)

# print(x_train.shape,y_train.shape,x_test.shape,y_test.shape)

#Till here we have data splitted with the values in log.
# ==================================================================================================


#Libraries import
import sklearn
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix,ConfusionMatrixDisplay,accuracy_score,recall_score,precision_score,f1_score

# Random forest model
model_RndForest = RandomForestClassifier()
model_RndForest.fit(x_train,y_train)
Rnd_forest_predict = model_RndForest.predict(x_test)
# print(Rnd_forest_predict) 

# Logistic Regression Model
model_logReg = LogisticRegression()
model_logReg.fit(x_train,y_train)
logReg_predict = model_logReg.predict(x_test)
# print(logReg_predict)

# classfication report of randomforest
classification_re=classification_report(y_test,Rnd_forest_predict)
disp=ConfusionMatrixDisplay(confusion_matrix(y_test,Rnd_forest_predict))
print(disp.plot())
classification_re_reg=classification_report(y_test,logReg_predict)
disp_reg=ConfusionMatrixDisplay(confusion_matrix(y_test,logReg_predict))
print(disp_reg.plot())
# plt.show()
# Threshold'

from sklearn.metrics import confusion_matrix, precision_score, recall_score

# probability of High Risk (class 1) for each test gear
proba = model_logReg.predict_proba(x_test)[:, 1]

print("Threshold  Recall  Precision  Missed_HighRisk  False_Alarms")
for t in [0.5, 0.4, 0.3, 0.2]:
    pred = (proba >= t).astype(int)          # flag as High Risk if probability >= threshold
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"{t:<10} {recall_score(y_test, pred):.3f}   {precision_score(y_test, pred):.3f}      {fn:<16} {fp}")

# safety index
from Safety_index import safety_index, classify

# error in test data vs formula

test_array = np.asarray(data_test)
a = test_array[:,:7]
test_features_log = np.log(a)
test_labels = test_array[:,-1]
safety_index_array = np.empty(120)
test_predict_log = model_logReg.predict(test_features_log)
test_predict_forest = model_RndForest.predict(test_features_log)


# Error for Logistic model 
count = 0
for i in range(120):
# safety_index(m, z, b, T_Nm, rpm, sut, temp):
   safety_index_array[i] =  safety_index(a[i][0], a[i][1], a[i][2], a[i][3], a[i][4] ,a[i][5],a[i][6])

   if safety_index_array[i] >= 1 and test_predict_log[i] == 1:
       
       print("For the gear with these featurses\n",a[i,:], "\nSafety index is greater than 1(safer) but model predicts the opposite")
       if test_labels[i] == 1:
           print("This gear has label error")
       else:
           print("Our model has wrong prediction")
   elif safety_index_array[i] <1 and test_predict_log[i] == 0:
       print("For the gear with these featurses\n",a[i,:], "\nSafety index is less than 1(risky) but model predicts the opposite")
       if test_labels[i] == 0:
            print("This gear has label error")
       else:
            print("Our model has wrong prediction")
   elif (safety_index_array[i] >= 1 and test_predict_log[i] == 0):
               if test_labels[i] == 1:
                   print("For the gear with these featurses\n",a[i,:], "\nSafety index is greater than 1(safer) but model predicts the opposite")
                   print("This gear has label error")
               
   elif (safety_index_array[i] < 1 and test_predict_log[i] == 1):
                if test_labels[i] == 0:
                    print("For the gear with these featurses\n",a[i,:], "\nSafety index is greater than 1(safer) but model predicts the opposite")
                    print("This gear has label error")
                
                    
    
         


