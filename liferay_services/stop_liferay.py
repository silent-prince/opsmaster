from ssh_manager import SSHManager
from display_cmd import add_progress,empty_results
import streamlit as st
from constants import *
import time

def stop_liferay(sudo_password:str,ssh_obj:SSHManager):
    empty_results()
    
    liferay_stop_command="service liferay-service stop"
    processor_command="pgrep -f 'org.apache.catalina.startup.Bootstrap'"
    liferay_status_command= "systemctl is-active liferay-service"
    print("sudo_password ",sudo_password)

    add_progress("pre check before stoping ........ :) ",PRE_CHECK)

    add_progress("checking liferay status ........ :) ",WARNING)
    result=ssh_obj.run(command=liferay_status_command,sudo=True,sudo_password=sudo_password)
    print(" result ",result)
    if isinstance(result, dict):
        status = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if status == "active":
             add_progress("liferay is active ",PRE_SUCCESS)
        elif status == "inactive":
            add_progress("liferay is not active terminating flow please do manually",ERROR)
            return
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
        elif exit_code == 1:
            add_progress("iferay processor is not running terminating flow please do manually",ERROR)
        else:
            add_progress(f"Error while checking Liferay process please check manually: {error}",ERROR)
            return
        
    add_progress("all pre check is completed stopping server now please wait.... ",WAITING)
    ssh_obj.run(command=liferay_stop_command,sudo=True,sudo_password=sudo_password)
    add_progress("checking liferay status ........ :) ",WARNING)
    result=ssh_obj.run(command=liferay_status_command,sudo=True,sudo_password=sudo_password)
    if isinstance(result, dict):
        status = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if status == "inactive":
             add_progress("liferay is inactive ",PRE_SUCCESS)
        elif status == "active":
            add_progress("liferay state should be inactive now liferay stop didnt work please try manually",ERROR)
            return
        else:
            add_progress(f"Unexpected Liferay service status: {status or error}",ERROR)
            return
        
    add_progress("checking liferay processor ........ :) ",WARNING)
    max_attempts = 3
    for attempt in range(max_attempts):
        result=ssh_obj.run(command=processor_command,sudo=False,sudo_password=sudo_password)
        if isinstance(result, dict):
            exit_code = result.get("exit_code")
            pid = result.get("stdout", "").strip()
            error = result.get("stderr", "").strip()
            if exit_code == 0 and pid:
                add_progress(f"Liferay process is still running with PID: {pid}",ERROR)
                add_progress(f"killig liferay processor with PID: {pid}",WARNING)
                kill_command = f"kill -9 {pid}"
                add_progress(f"pid kill attempeted waiting for 5 sec to checking liferay processor again attempt count {attempt}........ ",WARNING)
                time.sleep(5)
                ssh_obj.run(command=kill_command,sudo=True,sudo_password=sudo_password)
            elif exit_code == 1:
                add_progress("liferay processor is stopped ",PRE_SUCCESS)
                break
            else:
                add_progress(f"Error while checking Liferay process please check manually: {error}",ERROR)
                return
        if attempt== max_attempts-1:
            add_progress(f"tried {max_attempts} times to stop the processor couldnt stop it please do it manually...",ERROR)
            add_progress(f"stoppig flow: {error}",ERROR)
            return
    add_progress("Liferay is completely stopped, all flow completed  ",SUCCESS)
        #time.sleep(2)
        