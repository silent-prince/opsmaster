from ssh_manager import SSHManager
from display_cmd import add_progress,empty_results
import streamlit as st
from constants import *
import time

def status_liferay(sudo_password:str,ssh_obj:SSHManager):
    empty_results()
    processor_command="pgrep -f 'org.apache.catalina.startup.Bootstrap'"
    liferay_status_command= "systemctl is-active liferay-service"
    add_progress("checking liferay status ........ :) ",WARNING)
    result=ssh_obj.run(command=liferay_status_command,sudo=True,sudo_password=sudo_password)
    status_check=False
    processor_check=False
    if isinstance(result, dict):
        status = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if status == "active":
             add_progress("liferay is active ",PRE_SUCCESS)
             status_check=True
        elif status == "inactive":
            add_progress("liferay is inactive",WARNING)
        else:
            add_progress(f"Unexpected Liferay service status: {status or error}",ERROR)
            return
       
    add_progress("checking liferay processor ........ :) ",WARNING)
    result=ssh_obj.run(command=processor_command,sudo=False,sudo_password=sudo_password)
    if isinstance(result, dict):
        exit_code = result.get("exit_code")
        pid = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if exit_code == 0 and pid:
            add_progress(f"Liferay process is running with PID: {pid}",PRE_SUCCESS)
            processor_check=True
        elif exit_code == 1:
            add_progress("iferay processor is not running ",WARNING)
        else:
            add_progress(f"Error while checking Liferay process please check manually: {error}",ERROR)
            return
    if status_check and processor_check:
        add_progress("both liferay status and processor are running  ",SUCCESS)
    elif status_check and not processor_check:
        add_progress(" liferay status is active but liferay processor is not running  please verify manually",ERROR)
    elif not status_check and processor_check:
            add_progress("liferay status is inactive but liferay processor is running  please verify manually",ERROR)
    else:
        add_progress("both liferay status and processor are stopped  ",SUCCESS)
        #time.sleep(2)
       


