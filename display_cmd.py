import streamlit as st
from constants import *

status_history = []
process_box = None
terminal_box=None


def set_process_box(box,terminal):
    global process_box
    global terminal_box
    process_box = box
    terminal_box=terminal


def empty_results():
    status_history.clear()


def render_process_box():
    if process_box is None:
        return

    with process_box.container(border=True):
        st.markdown("### ⚙️ Ongoing Process")

        for item in status_history:
            if item["state"] == WARNING:
                st.write(f"{item['text']} 🟡")
            elif item["state"] == WAITING:
                st.write(f"{item['text']} ✋😮🤚")
            elif item["state"] == PRE_CHECK:
                st.write(f"{item['text']} 🚦")
            elif item["state"] == PRE_SUCCESS:
                st.write(f"{item['text']} 🟢")
            elif item["state"] == SUCCESS:
                st.write(f"{item['text']} ✅")
            elif item["state"] == ERROR:
                st.write(f"{item['text']} ❌")
            else:
                st.write(item["text"])


def add_progress(text, state):
    status_history.append({
        "text": text,
        "state": state
    })
    render_process_box()
def render_terminal(text):
        terminal_box.code(
                text,
                language="bash",
                height=400
            )