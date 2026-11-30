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
plt.show()






