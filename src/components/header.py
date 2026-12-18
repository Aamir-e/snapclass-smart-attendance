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


# def header_dashboard():
#     # Use a direct CDN link to the image file (.png or .svg)
#     logo = "https://cdn-icons-png.flaticon.com/512/3589/3589030.png"
    
#     st.markdown(f"""
#         <div style='display:flex; align-items:left; justify-content:left; margin-bottom:30px;'>
#             <img src='{logo}' style='height:80px;' />
#             <h2 style='text-align:left; color:#5865F2; margin-top:10px;'>SNAP<br>CLASS</h2>
#         </div>
#         """, unsafe_allow_html=True)


def header_dashboard():
    logo = "https://cdn-icons-png.flaticon.com/512/3589/3589030.png"
    st.markdown(f"""
        <div style='display:flex; align-items:center; justify-content:flex-start; gap:14px; margin-bottom:18px;'>
            <img src='{logo}' style='height:76px; width:auto; display:block; flex-shrink:0;' />
            <h5 style='text-align:left; color:#5865F2; margin:0; padding:0; line-height:0.95;'>SNAP<br>CLASS</h5>
        </div>
    """, unsafe_allow_html=True)