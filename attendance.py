import streamlit as st
import numpy as np
import pandas as pd
import os
import cv2
import face_recognition
from datetime import date
import time
import plotly.express as px

def takeAttendance():
    studentFaces = []
    studentNames = []
    os.makedirs("./Attendance", exist_ok=True)
    folder = "./student"
    for file in os.listdir(folder):

        #For Mac OS Specially Can be done on Windows As well
        if not (file.lower().endswith((".jpg",".jpeg",".png"))):
            continue

        studentImage = face_recognition.load_image_file(os.path.join(folder,file))
        studentEncode = face_recognition.face_encodings(studentImage)[0]
        studentFaces.append(studentEncode)
        studentNames.append([file.split("_")[0],"Absent"])
    image = st.camera_input("Capture Image")
    if image is not None:
        bytesData = image.getvalue()
        imageArray = cv2.imdecode(np.frombuffer(bytesData,np.uint8),cv2.IMREAD_COLOR)
        Date = date.today().strftime("%Y-%m-%d")
        file = "./Attendance/" +str(Date) + ".jpg"
        with open(file,"wb") as file:
            file.write(image.getbuffer())

        faceLocations = face_recognition.face_locations(imageArray)
        ROI = [imageArray[top:bottom+5, left:right+5].copy() for (top, right, bottom, left) in faceLocations]

        st.write("Number of face in picture : ", len(faceLocations))


        if faceLocations:

            for faceIndex, roi in enumerate(ROI):
                face_encoding_in_roi = face_recognition.face_encodings(roi)
                if face_encoding_in_roi:
                    face = face_encoding_in_roi[0]
                    matches = face_recognition.compare_faces(studentFaces, face)
                else:
                    warning = st.warning("Image not Detected Properly", icon = "⚠️")
                    time.sleep(2)
                    warning.empty()

                for i, match in enumerate(matches):
                    if match:
                        for j in range(len(studentNames)):
                            studentNames[i][1] = "Present"
                            break

            result = pd.DataFrame(studentNames,columns=["Student Name", "Status"]).sort_values(by = "Student Name", ascending = True).reset_index(drop = True)
            result.index += 1
            result["Date"] = date.today().strftime("%Y-%m-%d")
            result.to_csv("Attendance.csv", index = True)
            return result
            

def viewAttendance(attendanceDf):
    st.write("### Latest Attendance Record")
    st.write(attendanceDf)
    file_path = "Attendance.csv"

    with open(file_path, "r") as f:
        csv_data = f.read()

    st.download_button(label="Download Attendance", data=csv_data, file_name= "Attendance.csv" ,mime = "text/csv" )

    st.write("### Attendance Summary")
    status_counts = attendanceDf['Status'].value_counts()
    fig = px.pie(
        status_counts, 
        values=status_counts.values, 
        names=status_counts.index, 
        title='Attendance Status Distribution',
        color_discrete_map={'Present':'green', 'Absent':'red'} 
    )
    st.plotly_chart(fig, use_container_width=True)