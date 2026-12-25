
import streamlit as st


def footer_home():
    st.markdown("""
        <div style="
            margin-top: 2rem;
            padding: 12px;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
            color: white;
            font-size: 14px;
        ">
            <span>
                Developed by <strong>Team</strong>
                &nbsp;|&nbsp; SnapClass AI Attendance
            </span>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="
            margin-top: 2rem;
            padding: 12px;
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
            color: black;
            font-size: 14px;
        ">
            <span>
                Developed by <strong>Moti Ram | Bhavish | Muzamil</strong>
                &nbsp;|&nbsp; SnapClass AI Attendance
            </span>
        </div>
    """, unsafe_allow_html=True)
