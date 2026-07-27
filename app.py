import streamlit as st
from ssh_manager import SSHManager
from constants import *
from commands_flow import COMMANDS_FLOW
from commands import COMMANDS
from nodes import NODES
import time
from liferay_services.start_liferay import start_liferay
from liferay_services.stop_liferay import stop_liferay
from liferay_services.status_liferay import status_liferay
from display_cmd import set_process_box
# --------------------------
# Session State
# --------------------------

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

if "current_node" not in st.session_state:
    st.session_state.current_node = None

if "pending_command" not in st.session_state:
    st.session_state.pending_command = None

if "sure_execute" not in st.session_state:
    st.session_state.sure_execute = False

if "sudo_password" not in st.session_state:
    st.session_state.sudo_password = None


st.set_page_config(
    page_title="OpsMaster",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 OpsMaster")
st.caption(" Operations Console")

# ===========================
# Connection
# ===========================

with st.container(border=True):

    st.subheader("Connection")

    if not st.session_state.connected:

        c1, c2, c3, c4, c5 = st.columns([2, 2, 2, 2, 1])
        with c1:
            selected_node = st.selectbox(
                "Node",
                list(NODES.keys())
            )
        with c2:
            host = NODES[selected_node]["host"]
            st.text_input("Server", value=host,disabled=True)
        with c3:
            username = NODES[selected_node]["username"]
            st.text_input("Username", value=username,disabled=True)

        with c4:
            #password="vikas"
            #st.text_input("Password",value=password, type="password",disabled=True)
            password = st.text_input("Password", type="password",)

        with c5:
            st.write("")
            st.write("")
            connect = st.button(
                "Connect",
                use_container_width=True
            )

        if connect:

            status, msg = st.session_state.ssh.connect(
                host=NODES[selected_node]["host"],
                #port=NODES[selected_node]["port"],
                username=NODES[selected_node]["username"],
                password=password,
                #bastion_host=NODES[selected_node]["bastion_host"],
                #bastion_port=NODES[selected_node]["bastion_port"]
            )

            if status:

                st.session_state.connected = True
                st.session_state.ssh_status = SSH_CONNECTED
                st.session_state.current_node = selected_node
                st.session_state.server=NODES[selected_node]["host"]
                st.rerun()

            else:

                st.error(msg)

    else:
        left, right = st.columns([5,1])

        with left:
            #st.success("🟢 Connected")
            st.success(
                f" 🟢 Connected to {st.session_state.current_node}"
            )

        with right:

            if st.button(
                "Disconnect",
                use_container_width=True
            ):

                st.session_state.ssh.disconnect()
                st.session_state.sudo_password = None
                st.session_state.connected = False
                st.session_state.ssh_status = SSH_DISCONNECTED
                st.session_state.current_node=None

                st.rerun()
        a, b, _, _ = st.columns([2, 2, 2, 2])
        if st.session_state.sudo_password is not None:
            with a:
                st.success(
                    f" 🟢 sudo password verified"
                )
        else:
            with a:
                password_su = st.text_input(
                    "Enter Sudo Password",
                    type="password",
                    key="sudo_pwd"
                )
            with b:
                st.write("")
                st.write("")
                verify = st.button("Verify",use_container_width=True)
            if verify:
                result = st.session_state.ssh.run(
                    command="whoami",
                    sudo=True,
                    sudo_password=password_su,
                )

                if (
                    result["exit_code"] == 0
                    and result["stdout"].strip() == "root"
                ):
                    st.session_state.sudo_password = password_su
                    st.rerun()
                else:
                    st.error("❌ Invalid sudo password")

# ===========================
# Operations
# ===========================
if st.session_state.current_node and st.session_state.sudo_password:
    mmm,_=st.columns([5,5])
    left,right,env,cmd_props,extra = st.columns([1,1,1,1,1])

    with left:

        # Get services allowed for selected node
        node_services = NODES[st.session_state.current_node].get("services", [])

        # Filter COMMANDS_FLOW categories
        available_categories = [
            category
            for category in COMMANDS_FLOW.keys()
            if category.lower() in [service.lower() for service in node_services]
        ]

        category = st.selectbox(
            "Category",
            available_categories
        )

    with right:

        action = st.selectbox(
            "Action",
            list(COMMANDS_FLOW[category].keys())
        )
    selected = COMMANDS_FLOW[category][action]
    managed_nodes = NODES[st.session_state.current_node].get("managed_nodes", [])
    command_extension=None
    if managed_nodes:
        command_extension=""
        with env:
            envr = st.selectbox(
                "env",
                list(managed_nodes.keys())
            )
        with cmd_props:
            cmd_props= st.selectbox(
                "params",
                list(managed_nodes.get(envr).keys())
            )
        for key,value in managed_nodes.get(envr).get(cmd_props).items():
            command_extension+=" --"+key+" "+value+" "
        command_extension+=" --elb "+cmd_props
    print("command_extension ",command_extension)
    current_operation = f"{category}:{action}"
    if st.session_state.get("last_operation") != current_operation:
        st.session_state.last_operation = current_operation
        st.session_state.sure_execute = False

    can_execute = st.session_state.sure_execute if selected.get("confirm", False) else True
    with mmm:
        if not st.session_state.connected:
            st.info("🔌 Please connect to a server first.")
        elif selected.get("sudo", False) and st.session_state.sudo_password is None:
            st.info("🔑 Please verify your sudo password.")
        elif not can_execute:
            st.info("☑️ Please confirm before executing this command.")
    btn,_,_,_,_ = st.columns([1,1,1,1,1])
    with btn:
        st.write("")
        st.write("")
        execute = st.button(
            "▶ Execute",
            use_container_width=True,
            disabled=(
                not st.session_state.connected
                or not can_execute
                or (
                    selected.get("sudo", False)
                    and st.session_state.sudo_password is None
                )
            )
        )

    if selected.get("confirm", False):
        l,_,_,_,_=st.columns([1,1,1,1,1])
        with l:
            st.checkbox(
                selected.get("confirm_message","Confirm execution"),
                key="sure_execute"
            )
    if execute:
        if selected is None:
            st.stop()
            
        process_box = st.empty()
        terminal_box=st.empty()
        set_process_box(process_box,terminal_box)
        process = selected.get("process", "unknown")
        if process==START_LIFERAY:
            start_liferay(st.session_state.sudo_password,st.session_state.ssh)
        elif process==STOP_LIFERAY:
            stop_liferay(st.session_state.sudo_password,st.session_state.ssh)  
        elif process==SERVICE_STATUS:
            status_liferay(st.session_state.sudo_password,st.session_state.ssh)


