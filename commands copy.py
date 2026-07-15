COMMANDS = {
    "Liferay": {
        "Start Server": {
            "command": "~/fake_liferay/start.sh",
            "stream": True,
            "sudo": True,
            "search_text":"Server startup in",
            "progress_text":"🟡 Starting Liferay...",
            "success_text":"🟢 Liferay Started Successfully",
            "confirm": True,
            "confirm_title": "Start Server",
            "confirm_message": "Are you sure you want to start the Liferay server?",

        },
        "Stop Server": {
            "command": "~/fake_liferay/stop.sh",
            "stream": True,
            "sudo": True,
            "search_text":"Server stopped in",
            "progress_text":"🟡 stopping Liferay...",
            "success_text":"🟢 Liferay stopped Successfully",
            "confirm": False,
            "confirm_title": "Stop Server",
            "confirm_message": "Are you sure you want to stop the Liferay server?",
        },
        "Restart Server": {
            "command": "~/fake_liferay/restart.sh",
            "stream": True,
            "sudo": False,
            "search_text":"Server startup in",
            "progress_text":"🟡 Restarting Liferay...",
            "success_text":"🟢 Liferay Restarted Successfully",
            "confirm": True,
            "confirm_title": "Restart Server",
            "confirm_message": "Are you sure you want to restart the Liferay server?",
        },
        "Service Status": {
            "command": "~/fake_liferay/status.sh",
            "stream": False,
            "sudo": False,
            "search_text":"Server startup in",
            "progress_text":"🟡 Checking Liferay Status...",
            "success_text":"🟢 Liferay Status",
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
            "command": "free -h",
            "stream": False
        },
        "Disk Usage": {
            "command": "df -h",
            "stream": False
        },
        "CPU Usage": {
            "command": "top -bn1 | head -15",
            "stream": False
        }
    }
}
