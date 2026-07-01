import os 
from dotenv import load_dotenv
import joblib
import tensorflow as tf

load_dotenv(override=True)

# load env variables 
App_Name = os.getenv("App_Name")
version = os.getenv("Version")
Secret_Api_Key = os.getenv("Secret_Api_Key")


# Source Folder Path
Src_Folder_Path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# load preprocessor and model
preprocessor = joblib.load(os.path.join(Src_Folder_Path , "artifacts" , "preprocessor.joblib" ))
best_model = tf.keras.models.load_model(os.path.join(Src_Folder_Path , "artifacts" , "best_model.keras"))