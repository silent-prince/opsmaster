import streamlit as st
import time

@st.dialog("🔐 Sudo Authentication")
def sudo_dialog():

    password = st.text_input(
        "Enter Sudo Password",
        type="password",
        key="sudo_pwd"
    )

    col1, col2 = st.columns(2)

    with col1:
        cancel = st.button(
            "Cancel",
            use_container_width=True
        )

    with col2:
        verify = st.button(
            "Verify",
            use_container_width=True
        )

    if cancel:
        st.rerun()

    if verify:

        result = st.session_state.ssh.run(
            command="whoami",
            sudo=True,
            sudo_password=password,
        )

        if (
            result["exit_code"] == 0
            and result["stdout"].strip() == "root"
        ):

            st.session_state.sudo_password = password

            st.success("Verified 1")
            time.sleep(2)
            st.rerun(scope="app")

        else:

            st.error("❌ Invalid sudo password")