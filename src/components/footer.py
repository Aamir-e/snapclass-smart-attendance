import streamlit as st

def footer_home():
    st.markdown(
        """
        <style>
        .footer {
            position: fixed;
            bottom: 10px;
            left: 0;
            width: 100%;
            text-align: center;
            font-size: 20px;
            color: white;
            z-index: 999;
        }
        </style>

        <div class="footer">
            YoYo
        </div>
        """,
        unsafe_allow_html=True
    )