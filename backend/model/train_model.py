import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
import joblib # for saving the model

def train_model(df):
    """train a machine learning model on the provided data frame"""
    # sepera dependent and independent columns
    x=df.drop("tip",axis=1)
    y = df["tip"]
    
    #Identify categorical and numerical columns
    catedorical_cols = x.select_dtypes(include=["category", "object"]).columns
    numerical_cols = x.select_dtypes(include=["int64", "float64"]).columns
     
    #one hot encoding for categorical variables
    preprocessor = ColumnTransformer(
        transformers=[
            ("num","passthrough",numerical_cols),
            ("cat",OneHotEncoder(),catedorical_cols),
        ]
    )
    # create a pipeline that first transforms the data the fits the model
    model=Pipeline(
        steps=[
            ("preprocessor",preprocessor),
            ("regressior",RandomForestRegressor(n_estimators=100,random_state=0)),
            
        ]
    )
    
    #split the data into training state and testing state
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0)
    
    # fit model
    model.fit(x_train,y_train)
    
    return model 
    