
import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase
import time
from PIL import Image


@st.dialog("Capture or upload photos")
def add_photos_dialog():

    if 'photo_tab' not in st.session_state:
        st.session_state.photo_tab = 'camera'

    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    t1, t2 = st.columns(2)

    with t1:
        type_camera = (
            "primary"
            if st.session_state.photo_tab == 'camera'
            else 'tertiary'
        )

        if st.button('Camera', type=type_camera, width='stretch'):
            st.session_state.photo_tab = 'camera'
            st.rerun()

    with t2:
        type_upload = (
            "primary"
            if st.session_state.photo_tab == 'upload'
            else 'tertiary'
        )

        if st.button('Upload photos', type=type_upload, width='stretch'):
            st.session_state.photo_tab = 'upload'
            st.rerun()

    # Camera section
    if st.session_state.photo_tab == 'camera':

        cam_photo = st.camera_input('Take Snapshot', key='dialog_cam')

        if cam_photo:
            st.session_state.attendance_images.append(
                Image.open(cam_photo).copy()
            )

            st.toast('Photo Captured')
            st.rerun()

    # Upload section
    elif st.session_state.photo_tab == 'upload':

        uploaded_files = st.file_uploader(
            'Choose image files',
            type=['jpg', 'png', 'jpeg'],
            accept_multiple_files=True,
            key='dialog_upload'
        )

        if uploaded_files:
            for f in uploaded_files:
                st.session_state.attendance_images.append(
                    Image.open(f).copy()
                )

            st.toast('Photos Uploaded Successfully')
            st.rerun()

    st.divider()

    st.write(
        f"Total photos added: {len(st.session_state.attendance_images)}"
    )

    if st.button('Done', type='primary', width='stretch'):
        st.rerun()
