import streamlit as st
from src.ui.base_layout import base_style_layout, base_style_dashboard
from src.components.header import header_dashboard
import numpy as np
from PIL import Image
from src.database.config import supabase
from src.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import get_all_students, create_student,get_students_attendence,get_students_subjects,unenroll_student_to_subject
import time
from src.components.dialog_enroll import enroll_dialog
from src.components.student_card import subject_card



def student_dashboard():
    student = st.session_state.student_data
    student_id = student['student_id']
    # st.markdown("""
    #         <style>
    #             div[data-testid="stHeading"] h2,
    #             div[data-testid="stHeading"] h3 {
    #                 margin-top: -12px;
    #             }
    #         </style>
    #     """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1.2, 1], vertical_alignment="top", gap="large")
    
    with col1:
        header_dashboard()
        st.header("Student Profile",text_alignment='center')
    
    with col2:
        # Optional: nudge button down slightly so it aligns nicely with the header block
        #st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
            st.subheader(f'Welcome : {student['name']}')
            if st.button("Logout",shortcut='control+backspace',type='secondary'):
                st.session_state.is_logged_in = False
                del st.session_state.student_data
                st.rerun()

    col1, col2 = st.columns(2)
    with col1:
        header_dashboard()
        st.header('Your Enrolloed subjects')
    
    with col2:
        # Optional: nudge button down slightly so it aligns nicely with the header block
        #st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
            st.subheader(f'Welcome : {student['name']}')
            if st.button("Enroll in subject",shortcut='control+backspace',type='secondary'):
                enroll_dialog()

    st.divider()

    with st.spinner('Loading your enrolled data'):
        subjects = get_students_subjects(student_id)
        logs = get_students_attendence(student_id)

    stats_map ={}
    for log in logs:
        sid=log['subject_id']
        if sid not in stats_map:
            stats_map[sid] = {'total':0,'attended':0}

        stats_map[sid]['total']+=1

        if logs[0].get('is_present'):
            stats_map[sid]['attended'] += 1
    cols = st.columns(2)
    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']

        stats = stats_map.get(sid, {"total": 0, "attended": 0})

        def unenroll_button():
            if st.button("Unenroll from this course", type="secondary", key=f"unenroll_{sid}"):
                unenroll_student_to_subject(student_id, sid)
                st.rerun()  # Optional: refresh UI after unenrolling if your db helper doesn't

        with cols[i % 2]:
            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],
                stats=[
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button,  # Fixed from unenroll_btn in the screenshot
            )


def student_screen():
    base_style_dashboard()
    base_style_layout()
    col1, col2 = st.columns([1.2, 1], vertical_alignment="top", gap="large")

    if st.session_state.get('student_data'):
        student_dashboard()
        return 

    with col1:
        header_dashboard()
        st.header("Student Profile", text_alignment='center')

    st.space()

    with col2:
        # Optional: nudge button down slightly so it aligns nicely with the header block
        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
        if st.button("Back To Home", shortcut='control+backspace', type='secondary'):
            st.session_state["login_type"] = None
            st.rerun()

    st.header("Login To Your Student Profile", text_alignment='center')

    show_registration = False

    input_mode = st.radio(
        "Choose photo source",
        ["Use Camera", "Upload from Device"],
        horizontal=True,
    )

    photo_source = None
    if input_mode == "Use Camera":
        photo_source = st.camera_input("Place your face in the camera")
    else:
        photo_source = st.file_uploader(
            "Upload a clear face photo",
            type=["jpg", "jpeg", "png"],
        )

    if photo_source:
        img = np.array(Image.open(photo_source).convert("RGB"))

        with st.spinner('AI is scanni'):
            detected, all_ids, num_faces = predict_attendance(img)
            if num_faces == 0:
                st.warning("NO faac")

            elif num_faces > 1:
                st.warning('Mutliple faces')

            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()
                    student = next((s for s in all_students if s['student_id'] == student_id), None)

                    if student:
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student
                        st.toast(f"welcome back{student['name']}")
                        time.sleep(1)
                        st.rerun()
                else:
                    st.info("face not recog...may be new std")
                    show_registration = True

    if show_registration:
        with st.container(border=True):
            st.header('REg nerw profile')
            new_name = st.text_input('Enter your name')

            st.subheader('Optional Voice enrollment')
            st.info('Enroll your for voice only attendance only')

            audio_data = None

            try:
                audio_data = st.audio_input('Record a short phrase like i m present my name is aamir')
            except Exception:
                st.error('Audio data failed')

        if st.button('Create Account', type='primary'):
            response_data = None
            if new_name:
                with st.spinner('Creating profile..'):
                    img = np.array(Image.open(photo_source).convert("RGB"))
                    encodings = get_face_embeddings(img)
                    if encodings:
                        face_img = encodings[0].tolist()

                        voice_emb = None
                        if audio_data:
                            voice_emb = get_voice_embedding(audio_data.read())

                        response_data = create_student(new_name, face_embeddings=face_img, voice_embedding=voice_emb)
                        if response_data:
                            train_classifier()

                            st.session_state.is_logged_in = True
                            st.session_state.user_role = 'student'
                            st.session_state.student_data = response_data[0]
                            st.toast(f" Profile cre3ated : Hi{response_data[0].get('name', new_name)}")
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error("Couldmt capture ur facial feature for reg")
                    else:
                        st.error("Couldmt capture ur facial feature for reg")
            else:
                st.warning('please enter ur name')