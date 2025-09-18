import pandas as pd
import streamlit as st
import requests

st.title("Tip Prediction App")
st.write("please enter the details to get tip amount")
#input data
total_bill = st.number_input("Total Bill",min_value=0)
sex = st.selectbox("Sex",options=["Male","Female"])
smoker = st.selectbox("Smoker",options=["Yes","No"])
day = st.selectbox("Day",options=["Thur","Fri","Sat","Sun"])
time = st.selectbox("Time",options=["Lunch","Dinner"])
size = st.number_input("Size",max_value=10)

if st.button("Predict"):
    input_data = {
        "total_bill":total_bill,
        "sex":sex,
        "smoker":smoker,
        "day":day,
        "time":time,
        "size":size
    }
    
    response =requests.post("http://127.0.0.1:5000/predict",json=input_data) 
    if response.status_code == 200:
       prediction = response.json().get("prediction")
       st.write("tip value is : ",int(prediction))
    else:
        st.write("error in prediction")   