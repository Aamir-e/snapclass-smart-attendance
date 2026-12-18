import streamlit as st
from src.database.db import create_subject

@st.dialog('Create New Subject')
def create_dialog_subject(teacher_id):
    st.write("Enter details of new subject ")
    subject_code = st.text_input("Enter subject code",placeholder='CS101')
    name = st.text_input("Enter name of the subject",placeholder='Computer Science')
    section = st.text_input("Enter section")

    if st.button('Create Subject',type='primary',width='stretch'):
        if subject_code or name or section or teacher_id:
            try:
              create_subject(subject_code, name, section, teacher_id)
              st.toast('Subject Created successfully')
              st.rerun()
            except Exception as e:
                st.error(f"error {e}")
        else:
            st.warning('Please fill all the information')