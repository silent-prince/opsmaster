from ssh_manager import SSHManager
from display_cmd import add_progress,empty_results,render_terminal
import streamlit as st
from constants import *
import time

def start_liferay(sudo_password:str,ssh_obj:SSHManager):
    empty_results()
    
    liferay_stop_command="service liferay-service start"
    processor_command="pgrep -f 'org.apache.catalina.startup.Bootstrap'"
    liferay_status_command= "systemctl is-active liferay-service"
    #log_command="tail -n 100 -F /home/vikas/liferay/liferay-portal/tomcat/logs/catalina.out"
    search_text="Server startup in"
    print("sudo_password ",sudo_password)

    add_progress("pre check before starting ........ :) ",PRE_CHECK)

    add_progress("checking liferay status ........ :) ",WARNING)
    result=ssh_obj.run(command=liferay_status_command,sudo=True,sudo_password=sudo_password)
    print(" result ",result)
    if isinstance(result, dict):
        status = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if status == "inactive":
             add_progress("liferay is inactive ",PRE_SUCCESS)
        elif status == "active":
            add_progress("liferay is already active terminating flow please do manually",ERROR)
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
            add_progress(f"Liferay process is already running with PID: {pid} terminating flow please do manually",ERROR)
            return
        elif exit_code == 1:
            add_progress("iferay processor is not running ",PRE_SUCCESS)
        else:
            add_progress(f"Error while checking Liferay process please check manually: {error}",ERROR)
            return
        
    add_progress("all pre check is completed starting server now please wait.....",WAITING)
    ssh_obj.run(command=liferay_stop_command,sudo=True,sudo_password=sudo_password)
    catalina_base=None
    timeout = 60  # seconds
    start = time.time()
    while time.time() - start < timeout:
        result = ssh_obj.run("ps -ef | grep org.apache.catalina.startup.Bootstrap | grep -oP '(?<=-Dcatalina.base=)\\S+' | head -1")
        catalina_base = result["stdout"].strip()
        print("catalina founder run")
        if catalina_base:
            break
        time.sleep(1)

    if not catalina_base:
        raise Exception("Unable to find catalina.base")
    log_command = f"tail -n 100 -F {catalina_base}/logs/catalina.out"
    logger=""
    for line in ssh_obj.stream(command=log_command,sudo=True,sudo_password=sudo_password):
        logger+=line+"\n"
        render_terminal(logger)
        if search_text in line:
            add_progress("liferay statrtup line found in logs ",SUCCESS)
            break
    add_progress("checking liferay status after starting server ........ :) ",WARNING)
    result=ssh_obj.run(command=liferay_status_command,sudo=True,sudo_password=sudo_password)
    if isinstance(result, dict):
        status = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if status == "inactive":
             add_progress("liferay state should be active now, liferay start didnt work properly please try manually",ERROR)
             return
        elif status == "active":
            add_progress("liferay is active ",PRE_SUCCESS)
        else:
            add_progress(f"Unexpected Liferay service status: {status or error}",ERROR)
            return
        
    add_progress("checking liferay processor after starting server ........ :) ",WARNING)
    result=ssh_obj.run(command=processor_command,sudo=False,sudo_password=sudo_password)
    if isinstance(result, dict):
        exit_code = result.get("exit_code")
        pid = result.get("stdout", "").strip()
        error = result.get("stderr", "").strip()
        if exit_code == 0 and pid:
            add_progress(f"Liferay process is running with PID: {pid}",PRE_SUCCESS)
        elif exit_code == 1:
            add_progress("liferay processor is still stopped, terminating flow please check manually",ERROR)
            return
        else:
            add_progress(f"Error while checking Liferay process please check manually: {error}",ERROR)
            return
    
    add_progress("Liferay started successfully, all flow completed  ",SUCCESS)
        #time.sleep(2)
        