import streamlit as st


def page():

    st.set_page_config(
        page_title="OpsMaster",
        page_icon="🚀",
        layout="wide"
    )

    st.title("🚀 OpsMaster")
    st.caption("Liferay Operations Console")


def connection_card():

    st.subheader("Connection")


def status_card():

    st.subheader("Status")


def operation_card():

    st.subheader("Operations")


def terminal_card():

    st.subheader("Terminal")
