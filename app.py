import streamlit as st
import numpy as np
from predict import student_percentage
st.title("percentage prediction app")
st.write("Input your data and check your Percentage:")
Midterm_Score=st.number_input('Enter Your midterm_Score:',0,100)

if st.button("predict"):
    input_data = [[Midterm_Score]]
    prediction = student_percentage(input_data)   #call function
    #print(prediction)
    #print(type(prediction))
    #print(prediction[0]) #index
    if prediction>=50:
        st.success('Congratulation you are pass')
        st.balloons()
    else:
        st.warning('Try again')