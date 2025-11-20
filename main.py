from streamlit_option_menu import option_menu
import streamlit as st
from newRecord import addNewStudent
from attendance import takeAttendance
from attendance import viewAttendance
import pandas as pd

st.sidebar.image("https://media.licdn.com/dms/image/v2/D4D03AQHGtGu5ub4CBg/profile-displayphoto-crop_800_800/B4DZijk47CGkAI-/0/1755091015501?e=1762387200&v=beta&t=GShe7VsCj5gDpiGT6GUDfTGS-AFlBITEHunKYMorWw8")
st.sidebar.markdown('''
        > Made by [*Tanmay Agarwal*](https://www.linkedin.com/in/tanmay-agarwal-496bb132a/)
''')

menuOptions = option_menu(None, ["Take Attendance", "View Attendance", "Add new student"], 
                          icons=["camera", "clock-history", "person-plus"], 
                          orientation="horizontal")

if 'attendanceDf' not in st.session_state:
        st.session_state.attendanceDf = pd.DataFrame(columns = ["Student Name", "Status", "Date"])

if menuOptions == "Add new student":
        addNewStudent()
elif menuOptions == "View Attendance":
        viewAttendance(st.session_state.attendanceDf)
elif menuOptions == "Take Attendance":
        st.session_state.attendanceDf = takeAttendance()