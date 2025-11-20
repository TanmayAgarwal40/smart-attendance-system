import streamlit as st
import uuid
import os

def addNewStudent():
    st.title("Add New Student")

    if "can_save" not in st.session_state:
        st.session_state.can_save = False

    col1, col2, col3, col4 = st.columns(4)
    faceName = col1.text_input("Enter Name")
    rollNumber = col2.text_input("Enter Roll Number").strip()

    message_placeholder = st.empty()
    button_placeholder = st.empty()

    os.makedirs("./student", exist_ok=True)

    if st.button("Submit Details"):
        if not faceName or not rollNumber:
            message_placeholder.error("Please enter both name and roll number.")
            st.session_state.can_save = False
        else:
            with open("rollnumber.txt", "a+") as f:
                f.seek(0)
                data = f.read().splitlines()

            if rollNumber in data:
                message_placeholder.warning("The student already exists.")
                edit = button_placeholder.button("✏️ Edit this Entry")
                if edit:
                    st.session_state.can_save = True
                    button_placeholder.empty()
                    message_placeholder.info("Edit mode activated — you can upload a new image.")
            else:
                with open("rollnumber.txt", "a") as f:
                    f.write(rollNumber + "\n")
                message_placeholder.success("Student added successfully!")
                st.session_state.can_save = True

    pic = col3.radio("Picture", options=["Upload", "Take a Picture"])
    if pic == "Upload":
        image = col4.file_uploader("Upload Picture", type=[".jpg", ".png", ".jpeg"])
    else:
        image = col4.camera_input("Capture Image")

    if faceName and image and st.session_state.can_save:
        filename = f"./student/{faceName}_{rollNumber}_{uuid.uuid1()}.jpg"
        with open(filename, "wb") as file:
            file.write(image.getbuffer())
        message_placeholder.success("📸 Image saved successfully!")
        st.session_state.can_save = False 