import streamlit as st


def base_style_home():
  st.markdown(
      """
        <style>
            .stApp{
                background:#5865F2 !important;
            }
            /* only the inner columns (Teacher / Student) become cards */
            .stApp div[data-testid="stColumn"] div[data-testid="stColumn"]{
                background-color: #E0E3FF !important;
                padding: 2rem 1rem !important;
                border-radius: 2.5rem !important;
                box-sizing: border-box !important;
                min-height: 330px;
            }
        </style>
    """,
      unsafe_allow_html=True,
  )


def base_style_dashboard():
  st.markdown(
      """
        <style>
            .stApp{
                background:#E0E3FF !important;
            }
        </style>
    """,
      unsafe_allow_html=True,
  )


def base_style_layout():
  st.markdown(
      """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

        /* Hide top header bar & Deploy button */
        header[data-testid="stHeader"],
        [data-testid="stAppDeployButton"],
        [data-testid="stToolbar"],
        #MainMenu,
        footer {
            display: none !important;
            visibility: hidden !important;
        }
           h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
           }
            h5 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
           }
            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.7rem !important;
                line-height: 1.1 !important;
                letter-spacing: 0.08em !important;
                color: #36454F !important;
                margin-bottom: 0rem !important;
           }
           h3, h4 {
                font-family: 'Outfit', sans-serif;
                color: white !important;
           }
           p {
                font-family: 'Outfit', sans-serif !important;
                color: black !important;
           }

           /* Button containers */
           button {
                background: #5865F2 !important;
                border-radius: 1.5rem !important;
                color: white !important;
                padding: 10px 20px !important;
                transition: 0.25s ease-in-out !important;
           }
           button[kind='secondary'] {
                background: #EB459E !important;
                border-radius: 1.5rem !important;
                color: white !important;
                padding: 10px 20px !important;
                transition: 0.25s ease-in-out !important;
           }
           button[kind='tertiary'] {
                background: black !important;
                border-radius: 1.5rem !important;
                color: white !important;
                padding: 10px 20px !important;
                transition: 0.25s ease-in-out !important;
           }

           /* Override <p> inside buttons so button labels stay white */
           button p,
           button[kind='secondary'] p,
           [data-testid="stBaseButton-secondary"] p {
                color: #FFFFFF !important;
           }
           button[kind='tertiary'] p {
                color: white !important;
           }

           button:hover {
                transform: scale(1.05);
           }
        </style>
    """,
      unsafe_allow_html=True,
  )