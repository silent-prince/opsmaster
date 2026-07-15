import streamlit as st

def load_css():
    st.markdown("""
    <style>

    /* Hide Streamlit Header */
    header {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    #MainMenu {
        visibility: hidden;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1rem;
        max-width: 1400px;
    }

    h1 {
        font-size: 2.6rem !important;
        font-weight: 700 !important;
    }

    h2 {
        margin-top: 10px !important;
        margin-bottom: 15px !important;
    }

    div[data-testid="stAlert"] {
        border-radius: 12px;
    }

    div[data-testid="stCodeBlock"] {
        border-radius: 12px;
        border:1px solid #333;
    }

    div[data-baseweb="select"]{
        font-size:14px;
    }

    div[data-testid="stButton"] button{

        width:160px;
        height:42px;

        border-radius:10px;

        font-weight:bold;

        background:#2563eb;

        color:white;

        border:none;
    }

    div[data-testid="stButton"] button:hover{

        background:#1d4ed8;

    }

    input{

        border-radius:8px !important;

    }

    </style>
    """, unsafe_allow_html=True)
