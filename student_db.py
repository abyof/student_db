import streamlit as st 
import re
import sqlite3
import pandas as pd
conn = sqlite3.connect("student.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS student(name TEXT, age INTEGER, gender TEXT, id_number TEXT PRIMARY KEY)")

st.title("👪STUDENT DATABASE")

st.write("This is the info of the students age, name and ids")

name = st.text_input("enter your name:")
age = st.number_input("Enter your age:", min_value= 1, step= 1 )
gender = st.selectbox("Enter your gender:",["Male", "Female"])
id_number = st.text_input("Enter you id_number: e.g. 0092/17")

if st.button("Save"):
    clean_name = name.strip()
    clean_id = id_number.strip()
    if not clean_name:
        st.error("name must not be empty!!!")
    elif not clean_id:
        st.error("Id_number must not be empty!!!")
    elif not re.match(r"^\d{4}/\d{2}$", clean_id):
        st.error(f"{id_number} is invalid id please provide in this format. e.g. 0089/17")
    else: 
        try:
            cursor.execute("INSERT INTO student VALUES (?, ?, ?, ?)", (clean_name, int(age), gender, clean_id))            
            conn.commit()
            st.success("You have successfully registered.")

        except sqlite3.IntegrityError:
            st.error(f"This id {id_number} already exists!!!")
                      
cursor.execute("SELECT * FROM student")

rows = cursor.fetchall()
if rows:
    df = pd.DataFrame(rows, columns= ["Name", "Age", "Gender", "Id_number"])
    st.table(df)
conn.close()
