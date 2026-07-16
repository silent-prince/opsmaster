COMMANDS_FLOW = {
    "Liferay": {
        "Start Server": {
           "flow": [
                    {
                        "step": "Liferay_status",
                        "save_as": "Liferay_status"#liferay_running or liferay_stopped
                    },
                    {
                        "check": "Liferay_status",
                        "check_status_success":"inactive",
                        "check_status_failed_message":"liferay is not in inactive state can not start please check manually",
                        "step": "Start_Server",
                        
                    },
                    {
                        "step": "Liferay_status"
                    }
                ],
            "confirm": True,
            "confirm_title": "Start Server",
            "confirm_message": "Are you sure you want to start the Liferay server?",

        },
        "Stop Server": {
            "flow": [
                    {
                        "step": "Liferay_status",
                        "save_as": "Liferay_status"#liferay_running or liferay_stopped
                    },
                    {
                        "check": "Liferay_status",
                        "check_status_success":"active",
                        "check_status_failed_message":"liferay is not in active state can not stop please check manually",
                        "step": "Stop_Server",
                        
                    },
                    {
                        "step": "Liferay_status"
                    }
                ],
            "confirm": True,
            "confirm_title": "Stop Server",
            "confirm_message": "Are you sure you want to stop the Liferay server?",
        },
        "Restart Server": {
            "flow": [
                    {
                        
                        "step": "Liferay_status",
                        "save_as": "Liferay_status"#liferay_running or liferay_stopped
                    },
                    {
                        "check": "Liferay_status",
                        "check_status_success":"active",
                        "check_status_failed_message":"liferay is not in active state can not stop please check manually",
                        "step": "Restart_Server",
                        
                    },
                    {
                        "step": "Liferay_status"
                    }
                ],
            "confirm": True,
            "confirm_title": "Restart Server",
            "confirm_message": "Are you sure you want to restart the Liferay server?",
        },
        "Service Status": {
            "flow":[{"step": "Liferay_status"}],
            "confirm": False,
        }
    },

    "Logs": {
        "Check Errors": {
            "command": "grep ERROR ~/liferay/logs/catalina.out",
            "stream": False
        },
        "Last 10 Lines": {
            "command": "tail -10 ~/liferay/logs/catalina.out",
            "stream": False
        }
    },

    "Linux": {
        "Memory Usage": {
            "flow":[{"step": "Memory_Usage"}],
            "confirm": False,
        },
        "Disk Usage": {
            "flow":[{"step": "Disk_Usage"}],
            "confirm": False,
        },
        "CPU Usage": {
            "flow":[{"step": "Disk_Usage"}],
            "confirm": False,
        }
    }
}
