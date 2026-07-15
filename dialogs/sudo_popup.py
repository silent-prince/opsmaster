import streamlit as st
from dialogs.popup import popup


def sudo_popup():

    def content():

        password = st.text_input(
            "Password",
            type="password",
            key="sudo_pwd"
        )

        c1, c2 = st.columns(2)

        cancel = c1.button("Cancel")

        verify = c2.button("Verify")

        return {
            "cancel": cancel,
            "verify": verify,
            "password": password
        }

    return popup(
        key="sudo",
        title="🔐 Sudo Authentication",
        body=content
    )