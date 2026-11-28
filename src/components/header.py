import streamlit as st

def header():
    # Use a direct CDN link to the image file (.png or .svg)
    logo = "https://cdn-icons-png.flaticon.com/512/3589/3589030.png"
    
    st.markdown(f"""
        <div style='display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px;'>
            <img src='{logo}' style='height:100px;' />
            <h1 style='text-align:center; color:#E0E3FF; margin-top:10px;'>SNAP</br>CLASS</h1>
        </div>
        """, unsafe_allow_html=True)