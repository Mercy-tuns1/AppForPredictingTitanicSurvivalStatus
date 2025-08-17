#Import Libraries
import streamlit as st
import joblib as jb

# Load the pre trained model
model = jb.load('Titanic_prediction_model.model')

# setting the title to be displayed
st.title('Titanic Prediction Website')


# creating an arrangement on how the columns will be displayed on the webpage
col1, col2 = st.columns(2)


# setting the features input
Pclass = col1.number_input("Enter the passenger's class (1, 2, 3)", min_value =1, max_value = 3, step = 1)
Sex = col2.selectbox("Enter the passenger's Gender", options = ['Male', 'Female'])
Age = col1.number_input("Enter the passenger's Age", min_value =0, max_value = 80, step = -1)
Sibling_Spouse = col2.number_input("Enter the total number of siblings and spouse that the passenger went with ", min_value =0, max_value = 8, step = 1)
Parent_Children = col1.number_input("Enter the total number of parent and children that the passenger went with ", min_value =0, max_value = 6, step = 1)

# Embarked = col2.selection("Select the passenger's Gender", options = ['S', 'C', 'Q'])


# convert categorical input(Sex) to numeric
Sex = 1 if Sex == 'Male' else 0


# Creating the function for the prediction
if st.button('Make your prediction'):
    input_data =  [[Pclass,Sex,Age,Sibling_Spouse,Parent_Children]]

    Prediction = model.predict(input_data)

    if Prediction ==1:
        st.success('The passenger is likely to survive')
    else:
        st.warning('The passenger is likely to die')