import streamlit as st
import time

@st.dialog("⚠️ Confirmation")
def confirmation_dialog(title, message):

    st.warning(message)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Cancel", use_container_width=True):
            st.session_state.confirm_result = False
            st.rerun()

    with col2:
        if st.button("Continue", use_container_width=True):
            st.session_state.confirm_result = True
            st.success("Verified")
            time.sleep(2)
            st.rerun(scope="app")