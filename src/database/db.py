
from src.database.config import supabase
import bcrypt


# ==========================================
# PASSWORD FUNCTIONS
# ==========================================

def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()


def check_pass(pwd, hashed):
    return bcrypt.checkpw(pwd.encode(), hashed.encode())


# ==========================================
# TEACHER FUNCTIONS
# ==========================================

def check_teacher_exists(username):
    response = supabase.table('teachers').select(
        'username'
    ).eq('username', username).execute()

    return len(response.data) > 0  # returns false if response < 0


def create_teacher(username, name, password):
    data = {
        'username': username,
        'password': hash_pass(password),
        'name': name
    }

    response = supabase.table("teachers").insert(data).execute()
    return response.data


def teacher_login(username, password):
    response = supabase.table('teachers').select("*").eq('username', username).execute()

    if response.data:
        teacher = response.data[0]

        if check_pass(password, teacher['password']):
            return teacher

    return None



# ==========================================
# STUDENT FUNCTIONS
# ==========================================

def get_all_students():
    response = supabase.table('students').select('*').execute()
    return response.data


def create_student(new_name, face_embeddings=None, voice_embedding=None):

    # Convert NumPy arrays into Python lists
    if face_embeddings is not None and hasattr(face_embeddings, 'tolist'):
        face_embeddings = face_embeddings.tolist()

    if voice_embedding is not None and hasattr(voice_embedding, 'tolist'):
        voice_embedding = voice_embedding.tolist()

    data = {
        'name': new_name,
        'face_embedding': face_embeddings,
        'voice_embedding': voice_embedding,
    }

    response = supabase.table('students').insert(data).execute()

    return response.data
# ==========================================
# SUBJECT FUNCTIONS
# ==========================================

def create_subject(subject_code, name, section, teacher_id):
    data = {
        "subject_code": subject_code,
        'name': name,
        'section': section,
        'teacher_id': teacher_id
    }

    response = supabase.table('subjects').insert(data).execute()
    return response.data


def get_teacher_subjects(teacher_id):
    response = supabase.table('subjects').select(
        '*,subject_students(count),attendence_logs(timestamp)'
    ).eq('teacher_id', teacher_id).execute()

    subjects = response.data

    for sub in subjects:

        # Calculate total students
        sub['total_students'] = (
            sub.get('subject_students', [{}])[0].get('count', 0)
            if sub.get('subject_students') else 0
        )

        # Calculate total classes
        attendance = sub.get('attendence_logs', [])

        unique_sessions = len(
            set(log['timestamp'] for log in attendance if log.get('timestamp'))
        )

        sub['total_classes'] = unique_sessions

        # Remove unnecessary nested data
        sub.pop('subject_students', None)
        sub.pop('attendence_logs', None)

    return subjects


# subject EXAMPLE output
#     [
#     {
#         'subject_name': 'Python',
#         'teacher_id': 5,
#         'total_students': 30,
#         'total_classes': 2
#     },
#     {
#         'subject_name': 'Mathematics',
#         'teacher_id': 5,
#         'total_students': 25,
#         'total_classes': 5
#     }
# ]


# ==========================================
# STUDENT ENROLLMENT FUNCTIONS
# ==========================================

def enroll_student_to_subject(student_id, subject_id):
    data = {
        'student_id': student_id,
        'subject_id': subject_id
    }

    response = supabase.table('subject_students').insert(data).execute()
    return response.data


def unenroll_student_to_subject(student_id, subject_id):
    response = supabase.table('subject_students').delete().eq(
        'student_id', student_id
    ).eq(
        'subject_id', subject_id
    ).execute()

    return response.data


# ==========================================
# STUDENT SUBJECT FUNCTIONS
# ==========================================

def get_students_subjects(student_id):
    response = supabase.table('subject_students').select(
        '*,subjects(*)'
    ).eq('student_id', student_id).execute()

    return response.data


# ==========================================
# STUDENT ATTENDANCE FUNCTIONS
# ==========================================

def get_students_attendence(student_id):
    response = supabase.table('attendence_logs').select(
        '*,subjects(*)'
    ).eq('student_id', student_id).execute()

    return response.data

from src.database.config import supabase

def create_attendance(logs):
    response = supabase.table("attendence_logs").insert(logs).select("*").execute()
    return response.data

def get_attendance_for_teacher(teacher_id):
    response = supabase.table('attendence_logs').select("*, subjects!inner(*)").eq('subjects.teacher_id', teacher_id).execute()
    return response.data