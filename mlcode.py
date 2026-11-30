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







