
import streamlit as st
from src.components.header import header
from src.ui.base_layout import base_style_layout, base_style_home
from src.components.footer import footer_home

def home_screen():
    header()
    base_style_layout()
    base_style_home()

    

    left, center, right = st.columns([1, 4, 1])

    with center:
        # st.markdown(
        #         "<h0 style='text-align: center;'>HOME</h0>",
        #         unsafe_allow_html=True
        #     )
        col1, col2 = st.columns(2)
        
        
        with col1:
            st.header("I'm Teacher",anchor=False)

            st.image(
                "https://cdn-icons-png.flaticon.com/512/9721/9721084.png",
                width=120)
            if st.button("Teacher", use_container_width=True,type="primary",icon=':material/arrow_outward:',icon_position='right'):
                st.session_state['login_type'] = 'teachers'
                st.rerun()

        with col2:
            st.header("I'm Student", anchor=False)
            st.image('https://cdn-icons-png.flaticon.com/512/2940/2940653.png',width=120)
            if st.button("Student", use_container_width=True,type="primary",icon=':material/arrow_outward:',icon_position='right'):
                st.session_state['login_type'] = 'student'
                st.rerun()

    footer_home()