import streamlit as st

import ui

from ssh_manager import SSHManager

from constants import *

from commands import COMMANDS


# -------------------------------------
# Session
# -------------------------------------

if "ssh" not in st.session_state:
    st.session_state.ssh = SSHManager()

if "connected" not in st.session_state:
    st.session_state.connected = False

if "terminal" not in st.session_state:
    st.session_state.terminal = DEFAULT_TERMINAL

if "service_status" not in st.session_state:
    st.session_state.service_status = SERVICE_STOPPED

if "ssh_status" not in st.session_state:
    st.session_state.ssh_status = SSH_DISCONNECTED


# -------------------------------------
# UI
# -------------------------------------

ui.page()


# -------------------------------------
# Connection
# -------------------------------------

ui.connection_card()

host = st.text_input(
    "Server",
    value="localhost"
)

username = st.text_input(
    "Username",
    value="vikas"
)

password = st.text_input(
    "Password",
    type="password"
)

if not st.session_state.connected:

    if st.button("Connect"):

        status, msg = st.session_state.ssh.connect(
            host,
            username,
            password
        )

        if status:

            st.session_state.connected = True

            st.session_state.ssh_status = SSH_CONNECTED

            st.rerun()

        else:

            st.error(msg)

else:

    st.success("Connected")

    if st.button("Disconnect"):

        st.session_state.ssh.disconnect()

        st.session_state.connected = False

        st.session_state.ssh_status = SSH_DISCONNECTED

        st.rerun()


# -------------------------------------
# Status
# -------------------------------------

ui.status_card()

col1, col2 = st.columns(2)

with col1:

    if st.session_state.ssh_status == SSH_CONNECTED:
        st.success("🟢 SSH Connected")
    else:
        st.error("🔴 SSH Disconnected")

with col2:

    if st.session_state.service_status == SERVICE_RUNNING:
        st.success("🟢 Running")

    elif st.session_state.service_status == SERVICE_STARTING:
        st.warning("🟡 Starting...")

    else:
        st.error("🔴 Stopped")


# -------------------------------------
# Operations
# -------------------------------------

ui.operation_card()

category = st.selectbox(
    "Category",
    list(COMMANDS.keys())
)

action = st.selectbox(
    "Action",
    list(COMMANDS[category].keys())
)

if st.button("Execute"):

    selected = COMMANDS[category][action]

    command = selected["command"]

    stream = selected["stream"]

    terminal = st.empty()

    output = ""

    if stream:

        for line in st.session_state.ssh.stream(command):

            output += line + "\n"

            terminal.code(output, language="bash")

        st.session_state.terminal = output

    else:

        output = st.session_state.ssh.execute(command)

        st.session_state.terminal = output


# -------------------------------------
# Terminal
# -------------------------------------

ui.terminal_card()

terminal_placeholder = st.empty()

terminal_placeholder.code(
    st.session_state.terminal,
    language="bash"
)
