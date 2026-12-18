import dlib
import numpy as np
from sklearn.svm import SVC
import face_recognition_models
import streamlit as st
from src.database.db import get_all_students


@st.cache_resource
def load_dlib_model():
    detector = dlib.get_frontal_face_detector()

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )  # 128 EMBEDDINGS

    return detector, sp, facerec


def get_face_embeddings(image_np):
    detector, sp, facerec = load_dlib_model()
    faces = detector(image_np, 1)

    encoding = []

    for face in faces:
        shape = sp(image_np, face)
        face_descriptor = facerec.compute_face_descriptor(image_np, shape, 1)  # It converts a human face into 128 numerical values that a machine learning algorithm can understand.

        encoding.append(np.array(face_descriptor))
    return encoding


def get_trained_model():
    X = []
    y = []

    student_db = get_all_students()

    if not student_db:
        return None

    for student in student_db:
        embedding = student.get('face_embedding')
        student_id = student.get('student_id')
        if embedding and student_id is not None:
            X.append(embedding)
            y.append(student_id)

    if len(X) == 0:
        return None

    clf = SVC(kernel='linear', probability=True, class_weight='balanced')
    if len(set(y)) >= 2:
        clf.fit(X, y)
    else:
        clf = None

    return {'clf': clf, 'X': X, 'y': y}


def train_classifier():
    st.cache_resource.clear()
    model_data = get_trained_model()
    return bool(model_data)


def predict_attendance(class_image_np):
    encodings = get_face_embeddings(class_image_np)

    detected_students = {}

    model_data = get_trained_model()

    if not model_data:
        return detected_students, [], len(encodings)

    clf = model_data['clf']
    X_train = model_data['X']
    y_train = model_data['y']

    all_students = sorted(list(set(y_train)))

    for encoding in encodings:
        if clf is not None and len(set(y_train)) >= 2:
            predicted_id = int(clf.predict([encoding])[0])  # Predicts st_id for each one by one
        else:
            predicted_id = int(all_students[0])

        idx = y_train.index(predicted_id)
        student_embedding = np.array(X_train[idx])

        best_match_score = np.linalg.norm(student_embedding - np.array(encoding))

        resemblance_threshold = 0.6

        if best_match_score <= resemblance_threshold:
            detected_students[predicted_id] = True

    return detected_students, all_students, len(encodings)