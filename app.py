import streamlit as st
import mysql.connector
from datetime import date
import pandas as p
import joblib
model = joblib.load("health_prediction_model.pkl")
#connecting mysql database
connection= mysql.connector.connect(
    host="localhost",
    user="root",
    password="MYsqlpass12",
    database="health_prediction"
)
cursor= connection.cursor()

st.title("Health Prediction Application")
#creating the patient details form 
name= st.text_input("Full Name")
dob= st.date_input("Date Of Birth",value=date(2003,1,1),min_value=date(1850, 1, 1),max_value=date.today())
email= st.text_input("Email Address")
glucose= st.number_input("Glucose")
haemoglobin= st.number_input("Haemoglobin")
cholesterol= st.number_input("Cholesterol")
submit= st.button("SUBMIT")
if submit:
    if name=="":
        st.error("Please enter Full Name")
    elif email=="":
        st.error("Please enter Email Address")
    elif "@" not in email or "." not in email:
        st.error("Enter valid Email Address")
    elif glucose<=0:
        st.error("glucose value must be greather than 0")
    elif haemoglobin<=0:
        st.error("haemoglobin value must be greater than 0")
    elif cholesterol<=0:
        st.error("cholesterol must be greater than 0")
    else:
        insert_patient_query="INSERT INTO Patients(Full_name,dob,email,glucose,haemoglobin,cholesterol,remarks) VALUES(%s,%s,%s,%s,%s,%s,%s)"
        prediction = model.predict([[glucose, haemoglobin, cholesterol]])[0]


        if prediction == 1:
            remarks = "High Diabetes Risk"
        else:
            remarks = "Low diabetes risk"
        if haemoglobin < 12:
            remarks += ", Low Haemoglobin"
        if cholesterol>250:
            remarks+=", High Cholesterol"
        
        patient_records=(name,dob,email,glucose,haemoglobin,cholesterol,remarks)
        cursor.execute(insert_patient_query,patient_records)
        connection.commit()
        #to see patient data inside streamlit
        st.subheader("Patient Data")
        select_query="SELECT *FROM Patients"
        cursor.execute(select_query)
        records=cursor.fetchall()
        #to delete patient records
        
        #pandas is used to see raw data into tables in streamlit
        patient_data= p.DataFrame(
            records,
            columns=["ID","Fullname","DOB","Email","Glucose","Haemoglobin","Cholesterol","Remarks"]

        )
        st.dataframe(patient_data)
        #DataFrame converts raw data while dataframe help to see the table in streamlit

        st.success("Submitted Successfully")
        st.subheader("Delete Patient")

delete_id = st.number_input(
    "Enter Patient ID to Delete",
    min_value=1,
    step=1,
    key="delete_id"
)

if st.button("Delete Patient"):
    delete_query = "DELETE FROM Patients WHERE id=%s"
    cursor.execute(delete_query, (delete_id,))
    connection.commit()
    st.success("Patient Deleted Successfully")
#updating patient data
st.subheader("Update Patient")

update_id = st.number_input(
    "Enter Patient ID to Update",
    min_value=1,
    step=1,
    key="update_id"
)

new_glucose = st.number_input(
    "New Glucose",
    min_value=1,
    key="new_glucose"
)

new_haemoglobin = st.number_input(
    "New Haemoglobin",
    min_value=1,
    key="new_haemoglobin"
)

new_cholesterol = st.number_input(
    "New Cholesterol",
    min_value=1,
    key="new_cholesterol"
)

if st.button("Update Patient"):

    prediction = model.predict(
        [[new_glucose, new_haemoglobin, new_cholesterol]]
    )[0]

    remarks_list = []

    if prediction == 1:
        remarks_list.append("High Diabetes Risk")
    else:
        remarks_list.append("Low Diabetes Risk")

    if new_haemoglobin < 12:
        remarks_list.append("Low Haemoglobin")

    if new_cholesterol > 250:
        remarks_list.append("High Cholesterol")

    remarks = ", ".join(remarks_list)

    update_query = """
    UPDATE Patients
    SET glucose=%s,haemoglobin=%s,cholesterol=%s,remarks=%s
    WHERE id=%s
    """

    values = (
        new_glucose,
        new_haemoglobin,
        new_cholesterol,
        remarks,
        update_id
    )

    cursor.execute(update_query, values)
    connection.commit()
    st.write("Records Updated:", cursor.rowcount)

    st.success("Patient Updated Successfully")
#it will always show you the data 
st.subheader("Patient Data")

select_query = "SELECT * FROM Patients"

cursor.execute(select_query)

records = cursor.fetchall()

patient_data = p.DataFrame(
    records,
    columns=[
        "ID",
        "Fullname",
        "DOB",
        "Email",
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Remarks"
    ]
)

st.dataframe(patient_data)

