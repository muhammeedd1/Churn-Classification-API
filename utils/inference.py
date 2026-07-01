import pandas as pd 

from .config import preprocessor, best_model
from .request import CustomerData
from .response import Predictionrespone

def predict_customer(customer : CustomerData) -> Predictionrespone :
    
    # Convert Data To Dictionary 
    customer_data = customer.model_dump()

    # Convert To DataFrame 
    df = pd.DataFrame([customer_data])

    # Preprocessing data
    df_preprocessed = preprocessor.transform(df)

    probability = float(best_model.predict(df_preprocessed , verbose= 0)[0][0])

    prediction = 1 if probability >= 0.5 else 0


    return Predictionrespone(
        prediction= prediction ,
        probability= probability
    )


