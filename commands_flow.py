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
                        "step": "Start_Server",
                        "flow_check": {
                            "liferay_stopped":{"process":"continue"},
                            "liferay_running":{"process":"break","break_message":"liferay is already running no need to start..."}
                        }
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
                        "step": "Stop_Server",
                        "flow_check": {
                            "liferay_running":{"process":"continue"},
                            "liferay_stopped":{"process":"break","break_message":"liferay is already stopped cant stop again.."}
                        }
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
                        "step": "Restart_Server",
                        "flow_check": {
                            "liferay_running":{"process":"continue"},
                            "liferay_stopped":{"process":"break","break_message":"liferay is stopped can not restart"}
                        }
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
