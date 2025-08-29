import numpy as np
import joblib
#model = joblib.load('saved/DTree_Diabetes.pkl')
def student_percentage(input):
    model = joblib.load('saved/linearregression.pkl')
    result = model.predict(input)
    return result

