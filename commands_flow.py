from constants import *

COMMANDS_FLOW = {
    "Liferay": {
        "Start Server": {
            "process":START_LIFERAY,
            "confirm": True,
            "confirm_title": "Start Server",
            "confirm_message": "Are you sure you want to start the Liferay server?",

        },
        "Stop Server": {
            "process":STOP_LIFERAY,
            "confirm": True,
            "confirm_title": "Stop Server",
            "confirm_message": "Are you sure you want to stop the Liferay server?",
        },
        "Restart Server": {
            "process":RESTART_LIFERAY,
            "confirm": True,
            "confirm_title": "Restart Server",
            "confirm_message": "Are you sure you want to restart the Liferay server?",
        },
        "Service Status": {
            "process":SERVICE_STATUS,
            "confirm": False,
        }
    },
    "c2_server":{
        "node health":{
            "process":NODE_HEALTH,
            "load_nodes":True
        },
        "node register":{
            "process":NODE_REGISTER,
            "load_nodes":True
        },
        "node deregister":{
            "process":NODE_DEREGISTER,
            "load_nodes":True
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
