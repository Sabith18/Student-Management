import streamlit as st
import sqlite3 as sq
import pandas as pd
from click import option

conn = sq.connect('student.db')
cursor = conn.cursor()
def create_table():
 table="""create table stu(
id text primary key,
name text not null,
email text not null,
phone integer unique not null check(length(phone)=10),
address text not null,
gender text not null,
age integer not null,
course text not null)
"""
 cursor.execute(table)
 # _______________________________________________
def add_student():
  name=st.text_input('Enter the Name:')
  email=st.text_input('Enter the Email:')
  phone=st.number_input('Enter the Phone:',min_values=0)
  address=st.text_input('Enter the Address:')
  gender=st.radio('gender',['Male','Female'])
  age=st.number_input('Enter the Age:',min_values=19,max_values=30)
  course=st.text_input('Enter the Course:')
  query = "select count(rowid)from stu"
  cursor.execute(query)
  res=cursor.fetchall()[0][0]
  ids ='STU'+name[:3]+str(res+1)
  create=st.button('Submit',type='primary')
  if create:
         q="insert into my_table values(?,?,?,?,?,?,?,?)"
         cursor.execute(q,(ids,name,email,phone,address,gender,age,course))
         conn.commit()
         st.success('Data Created Successfully...!')
         st.balloons()
#-----------------------------------------------------------------------------------------------------#
def display():
  query="select * from stu"
  cursor.execute(query)
  res=cursor.fetchall()
  r=pd.DataFrame(res,columns=['id','name','email','phone','address','gender','age','course'])
  st.table(r)
#-------------------------------------------------------------------------------------------------------#
def remove_student():
  phone=st.number_input('Enter the Phone:',min_values=0)
  delete=st.button('DELETE',type='primary')
  if delete:
     query="delete from stu where phone=?"
     cursor.execute(query,(phone,))
     conn.commit()
     st.success('Data Deleted Successfully...!')
#------------------------------------------------------------------------------------------------------
def update_student():
  phone=st.number_input('Enter the Phone:',min_values=0)
  course=st.text_input('Enter the Course:')
  update=st.button('UPDATE',type='primary')
  if update:
   query="update stu set course=? where phone=?"
   cursor.execute(query,(course,phone))
   conn.commit()
   st.success('Data Updated Successfully...!')
#------------------------------------------------------------------------------------------------------
st.title('Student Management System')

if 'is_logged' not in st.session_state:
     st.session_state.is_logged = False
 #create_table()
if not st.session_state.is_logged:
  u_n=st.text_input('Enter the Username:')
  password=st.text_input('Enter the Password:',type='password')
  login=st.button('Login')
  if login:
     if u_n=='Admin' and password=='Admin@123':
        st.session_state.is_logged = True
        st.rerun()
elif st.session_state.is_logged:
       operations=['add the student','remove the student','update the student','display the student']
       option=st.sidebar.selectbox('menu',operations)
       if option=='add the student':
         add_student()
       elif option=='remove the student':
        remove_student()
       elif option=='update the student':
        update_student()
       else:
        display()


             