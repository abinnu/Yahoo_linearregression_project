# -*- coding: utf-8 -*-
"""
Created on Sat Jun 14 17:21:49 2025

@author: abinnu
"""

import pandas as pd 
import numpy as np 


Data = pd.read_excel("D:/project_linear_regression/dataset/yahoo_data.xlsx")
Data.head() 

Data.isnull().sum()


import matplotlib.pyplot as plt
import seaborn as sns

sns.scatterplot(x="Open",y="Close*",data=Data)
plt.title("Open Vs Close Price")
plt.xlabel("Open Price")
plt.ylabel("Close Price")
plt.show()


X = Data[["Open"]]
Y = Data["Close*"]


from sklearn.model_selection import train_test_split 

xtrain,xtest,ytrain,ytest = train_test_split(X,Y,test_size=0.2,random_state=0)


from sklearn.linear_model import LinearRegression 

model = LinearRegression()
model.fit(xtrain,ytrain)

import joblib
joblib.dump(model,"D:/project_linear_regression/deployment/ml-yahoo-app/model/linear.pkl")



ypred = model.predict(xtest)
ypred


from sklearn.metrics import mean_squared_error

MSE = mean_squared_error(ytest,ypred)
MSE


from sklearn.metrics import mean_absolute_error

MAE = mean_absolute_error(ytest,ypred)
MAE


from sklearn.metrics import r2_score

R2score = r2_score(ytest,ypred)
R2score
