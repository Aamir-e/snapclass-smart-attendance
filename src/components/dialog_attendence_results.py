
import streamlit as st
from src.database.db import create_attendance


def show_attendance_result(df, logs):

    st.write("Please review attendance before confirming.")

    st.dataframe(df, hide_index=True, width="stretch")

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "Discard",
            width="stretch",
            key="discard_attendance"
        ):
            st.session_state.voice_attendance_results = None
            st.session_state.voice_attendance_subject_id = None
            st.rerun()

    with col2:
        if st.button(
            "Confirm & Save",
            width="stretch",
            type="primary",
            key="confirm_attendance"
        ):

            try:
                if not logs:
                    st.warning("No attendance records to save.")
                    return

                with st.spinner("Saving attendance to database..."):

                    response = create_attendance(logs)

                if response and len(response) == len(logs):

                    st.session_state.voice_attendance_results = None
                    st.session_state.voice_attendance_subject_id = None

                    st.success(
                        f"Successfully saved {len(response)} attendance records!"
                    )

                    st.balloons()

                else:
                    st.error(
                        "Attendance was not fully confirmed by Supabase. "
                        "Please check the database before retrying."
                    )

            except Exception as e:
                st.error(f"Failed to save attendance: {e}")


@st.dialog("Attendance Reports")
def attendence_result_dialog(df, logs):
    show_attendance_result(df, logs)
