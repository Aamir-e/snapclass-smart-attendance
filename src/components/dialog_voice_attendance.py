
import streamlit as st
import pandas as pd
from datetime import datetime
from src.pipelines.voice_pipeline import process_bulk_audio
from src.database.config import supabase
from src.components.dialog_attendence_results import show_attendance_result


@st.dialog("Voice Attendance")
def voice_attendance_dialog(selected_subject_id):

    st.write(
        "Record audio of students saying 'I am present'. "
        "Then AI will recognize the students."
    )

    # Check whether previous attendance results exist
    saved_results = st.session_state.get("voice_attendance_results")

    if saved_results is not None:
        saved_subject_id = st.session_state.get(
            "voice_attendance_subject_id"
        )

        if saved_subject_id != selected_subject_id:
            st.session_state.voice_attendance_results = None
            saved_results = None

    audio_data = st.audio_input(
        "Record classroom audio",
        key=f"voice_audio_{selected_subject_id}",
    )

    if st.button(
        "Analyze Audio",
        width="stretch",
        type="primary"
    ):

        if audio_data is None:
            st.warning("Please record classroom audio before analyzing.")

        else:
            with st.spinner("Processing audio data..."):

                enrolled_res = (
                    supabase.table("subject_students")
                    .select("*, students(*)")
                    .eq("subject_id", selected_subject_id)
                    .execute()
                )

                enrolled_students = enrolled_res.data or []

                if not enrolled_students:
                    st.warning("No students enrolled in this course.")

                else:
                    candidates_dict = {
                        s["students"]["student_id"]: s["students"]["voice_embedding"]
                        for s in enrolled_students
                        if s.get("students")
                        and s["students"].get("voice_embedding")
                    }

                    if not candidates_dict:
                        st.error(
                            "No enrolled students have voice profiles registered."
                        )

                    else:
                        audio_bytes = audio_data.getvalue()

                        detected_scores = (
                            process_bulk_audio(
                                audio_bytes,
                                candidates_dict
                            ) or {}
                        )

                        results = []
                        attendance_to_log = []

                        current_timestamp = datetime.now().strftime(
                            "%Y-%m-%dT%H:%M:%S"
                        )

                        for node in enrolled_students:

                            student = node["students"]
                            sid = student["student_id"]

                            score = detected_scores.get(
                                sid,
                                detected_scores.get(str(sid), 0.0)
                            )

                            is_present = bool(score and score > 0)

                            results.append({
                                "Name": student["name"],
                                "ID": sid,
                                "Source": round(float(score), 3)
                                if is_present else "-",
                                "Status": "✅ Present"
                                if is_present else "❌ Absent",
                            })

                            attendance_to_log.append({
                                "student_id": sid,
                                "subject_id": selected_subject_id,
                                "timestamp": current_timestamp,
                                "is_present": is_present,
                            })

                        df_results = pd.DataFrame(results)

                        # Store results so they survive Streamlit reruns
                        st.session_state.voice_attendance_results = (
                            df_results,
                            attendance_to_log
                        )

                        st.session_state.voice_attendance_subject_id = (
                            selected_subject_id
                        )

    # IMPORTANT: Display results OUTSIDE the Analyze Audio button
    saved_results = st.session_state.get("voice_attendance_results")

    if saved_results is not None:

        df_results, attendance_to_log = saved_results

        st.divider()

        show_attendance_result(
            df_results,
            attendance_to_log
        )
