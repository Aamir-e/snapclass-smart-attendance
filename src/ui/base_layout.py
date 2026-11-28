import streamlit as st

def base_style_home():
    st.markdown("""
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
    """, unsafe_allow_html=True)

def base_style_dashboard():
    st.markdown("""
        <style>
            .stApp{
                background:#E0E3FF !important;
            }
            
        </style>

    """,unsafe_allow_html=True)

def base_style_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

           #MainMenu,footer,header{
           visibility:hidden;}
           .block-container{
            padding-top:1.5rem !important;
           }

           h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
           }
            h0 {
                font-family: 'Outfit', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
           }   
            h2 {
                font-family: 'Outfit', sans-serif !important;
                font-size: 2rem !important;
                line-height:1.1 !important;
                color: black !important;
                margin-bottom:0rem !important;
           }                      
           h3, h4, p{
            font-family: 'Outfit', sans-serif;
           }
           button{
                background: #5865F2 !important;
                border-radius:1.5rem;
                color: white !important;
                padding: 10px 20px !important;
                transition : 0.25s ease-in-out !important;
           }
           button[kind='secondary']{
                background: #EB459E !important;
                border-radius:1.5rem;
                color: white !important;
                padding: 10px 20px !important;
                transition : 0.25s ease-in-out !important;
           }

           button[kind='tertiary']{
                background: black !important;
                border-radius:1.5rem;
                color: green !important;
                padding: 10px 20px !important;
                transition : 0.25s ease-in-out !important;
           }
           button:hover{
           transform:scale(1.1)
           }

        </style>

    """,unsafe_allow_html=True)


