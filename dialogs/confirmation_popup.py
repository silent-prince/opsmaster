import streamlit as st
from dialogs.popup import popup


def confirmation_popup(title, message):

    def content():

        st.write(message)

        c1, c2 = st.columns(2)

        no = c1.button("No")

        yes = c2.button("Yes")

        return yes, no

    return popup(
        key="confirm",
        title=title,
        body=content
    )