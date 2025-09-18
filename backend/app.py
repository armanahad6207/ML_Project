from flask import Flask,request,jsonify
#flask is to read an api end point
#request is used to get data from the streamlit app
#jsonify is to convert the data into json  format and return it to the streamlit app
import joblib
import pandas as pd

app=Flask(__name__) # creating an object of tjhe flask class

#load the trained model
model = joblib.load("random_forest_model.pkl")

@app.route("/predict",methods=["POST"])
def predict():
    """API endpoint to get predictions from the trained model"""   
    data=request.json #get data from the request
    
    input_df = pd.DataFrame([{"total_bill":data["total_bill"], 
                              "sex":data["sex"],
                              "smoker":data["smoker"],
                              "day":data["day"],
                              "time":data["time"],
                              "size":data["size"]} ]) # convert data to data frame
    
    prediction = model.predict(input_df) #make prediction
    
    return jsonify({"prediction":prediction[0]}) #return prediction json
if __name__=="__main__":
 app.run(debug=True) # run the flask app