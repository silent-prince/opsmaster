import streamlit as st
from ssh_manager import SSHManager
from constants import *
from commands_flow import COMMANDS_FLOW
from commands import COMMANDS
from nodes import NODES
from dialogs.sudo_dialog import sudo_dialog
import time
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
    st.session_state.sudo_password = "vikas"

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
            password="vikas"
            st.text_input("Password",value=password, type="password",disabled=True)
            #password = st.text_input("Password", type="password",)

        with c5:
            st.write("")
            st.write("")
            connect = st.button(
                "Connect",
                use_container_width=True
            )

        if connect:

            status, msg = st.session_state.ssh.connect(
                host,
                username,
                password
            )

            if status:

                st.session_state.connected = True
                st.session_state.ssh_status = SSH_CONNECTED
                st.session_state.current_node = selected_node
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
                password_su="vikas"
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
mmm,_=st.columns([5,5])
left,right,btn,e,e = st.columns([1,1,1,1,1])

with left:

    category = st.selectbox(
        "Category",
        list(COMMANDS_FLOW.keys())
    )

with right:

    action = st.selectbox(
        "Action",
        list(COMMANDS_FLOW[category].keys())
    )
selected = COMMANDS_FLOW[category][action]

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
    _,_,l,_,_=st.columns([1,1,1,1,1])
    with l:
        st.checkbox(
            selected.get("confirm_message","Confirm execution"),
            key="sure_execute"
        )
        
# ch1,ch2,_=st.columns([1,1,5])
# with ch1:
#     show_errors = st.checkbox(
#         "Show ERROR",
#         value=True
#     )
# with ch2:
#     show_warnings = st.checkbox(
#         "Show WARNING",
#         value=True
#     )
if execute:

    if selected is None:
        st.stop()
    sudo = selected.get("sudo", False)
    if sudo:
        if st.session_state.sudo_password is None:
            st.stop()
    flows = selected.get("flow", [])
    context = {}
    process_box = st.empty()

    status_history = []
    def render_process_box():
        with process_box.container(border=True):
            st.markdown("### ⚙️ Ongoing Process")
            for item in status_history:
                if item["state"] == WARNING:
                    st.write(f" {item['text']} 🟡")
                elif item["state"] == SUCCESS:
                    st.write(f" {item['text']} ✅")
                elif item["state"] == ERROR:
                    st.write(f" {item['text']} ❌")
                else:
                    st.write(item['text'])
    def add_progress(text,state):
        status_history.append({
            "text": text,
            "state": state
        })
        render_process_box()

    for flow in flows:

        step = flow["step"]

        flow_selected = COMMANDS.get(step, {})
        if not flow_selected:
            st.error(f"Command '{step}' not found.")
            break

        # ----------------------------
        # Flow condition check
        # ----------------------------
        if "flow_check" in flow:

            if "flow_check" in flow:
                current_value = context.get(flow["check"])
                rule = flow["flow_check"].get(current_value)

            if rule:
                if rule["process"] == "break":
                    st.warning(rule["break_message"])
                    add_progress(rule["break_message"],ERROR)
                    break

        command = flow_selected["command"]
        stream = flow_selected.get("stream", False)
        init_command=flow_selected.get("init_command", None)
        progress_text = flow_selected.get("progress_text", "")
        process_result = flow_selected.get("procress_result", [])
        sudo = flow_selected.get("sudo", False)
        LoopCounter = flow_selected.get("LoopCounter", 1)
        SleepTimmer = flow_selected.get("SleepTimmer", 0)
        terminal = st.empty()

        if progress_text:
            add_progress(progress_text,RUNNING)

        output = ""

        # ----------------------------
        # Stream command
        # ----------------------------
        if stream:
            if init_command:
                st.session_state.ssh.run(
                    command=init_command,
                    sudo=sudo,
                    sudo_password=st.session_state.sudo_password
                )
            found = False
            for line in st.session_state.ssh.stream(
                command=command,
                sudo=sudo,
                sudo_password=st.session_state.sudo_password
            ):
                #print("line ",line)
                output += line+"\n"

                for result in process_result:
                    if result["search_text"] in line:
                        add_progress(result["success_text"],SUCCESS)
                        if "save_as" in flow:
                            context[flow["save_as"]]=result["command_status_code"]
                        found=True
                        break

                
                #terminal.code(output, language="bash")
                output_lines = output[-100:]
                terminal.code(
                    output,
                    language="bash",
                    height=400
                )
                #time.sleep(2)
                if found:
                    break
                

        # ----------------------------
        # Normal command
        # ----------------------------
        else:
            if init_command:
                st.session_state.ssh.run(
                    command=init_command,
                    sudo=sudo,
                    sudo_password=st.session_state.sudo_password
                )
            finalResult=None
            for i in range(LoopCounter):
                result = st.session_state.ssh.run(
                    command=command,
                    sudo=sudo,
                    sudo_password=st.session_state.sudo_password
                )
                if isinstance(result, dict):
                    result = result.get("stdout") or result.get("stderr", "")
                
                for result_cfg in process_result:
                    if result_cfg["search_text"] in result:
                        add_progress(result_cfg["success_text"],SUCCESS)
                        finalResult=result_cfg["search_text"]
                        break
                #print("looper here ",result)
                time.sleep(SleepTimmer)
                if finalResult:
                    output = result
                    if "save_as" in flow:
                        context[flow["save_as"]]=result_cfg["command_status_code"]
                    terminal.code(output, language="bash")
                    break
                

                

            
                    

        # ----------------------------
        # Save context
        # ----------------------------
        # if "save_as" in flow:

        #     value = output.strip().lower()

        #     if "RUNNING" in value:
        #         context[flow["save_as"]] = "RUNNING"
        #     elif "STOPPED" in value:
        #         context[flow["save_as"]] = "STOPPED"
        #     else:
        #         context[flow["save_as"]] = value
        #         st.session_state.terminal = output

            st.session_state.pending_command = None


# st.divider()

# st.subheader("Terminal")

# st.code(
#     st.session_state.terminal,
#     language="bash"
# )



