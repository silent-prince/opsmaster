COMMANDS={
    "Start_Server": {
        "init_command":"service liferay-service start",
        "command": "tail -n 100 -F /home/vikas/liferay/liferay-portal/tomcat/logs/catalina.out",
        "stream": True,
        "sudo": True,
        "progress_text": "Starting Liferay...",
        "procress_result": [
            {
                "search_text": "Server startup in",
                "success_text": "🟢 Liferay started successfully"
            }
        ]
    },

    "Stop_Server": {
        "init_command":"service liferay-service stop",
        "command": "systemctl is-active liferay-service",
        "stream": False,
        "sudo": True,
        "LoopCounter":10,
        "SleepTimmer":3,
        "progress_text": "Stopping Liferay...",
        "procress_result": [
            {
                "search_text": "inactive",
                "success_text": "🔴Liferay stopped successfully"
            }
        ]
    },

    "Restart_Server": {
        "init_command": "service liferay-service restart",
        "command": "tail -n 100 -F /home/vikas/liferay/liferay-portal/tomcat/logs/catalina.out",
        "stream": True,
        "sudo": True,
        "progress_text": "Restarting Liferay...",
        "procress_result": [
            {
                "search_text": "Server startup in",
                "success_text": "🟢 Liferay restarted successfully"
            }
        ]
    },
    "Liferay_status": {
        "command": "service liferay-service status",
        "stream": False,
        "sudo": True,
        "procress_result": [
            {
                "search_text": "Active: active (running)",
                "command_status_code": "liferay_running",
                "success_text": "🟢 Liferay is running"
            },
            {
                "search_text": "Active: inactive",
                "command_status_code": "liferay_stopped",
                "success_text": "🔴 Liferay is stopped"
            },
            {
                "search_text": "Active: failed",
                "command_status_code": "liferay_stopped",
                "success_text": "🔴 Liferay service failed"
            }
        ],
        "progress_text": " Checking Liferay Status...",
    },

    "Memory_Usage": {
        "command": "free -h",
        "stream": False,
        "sudo": True,
        "procress_result": [
            {
                "search_text": "Mem",
                "success_text": "🟢 fetched memory usage"
            },
            {
                "search_text": "",
                "success_text": "🔴 failed to fetched memory usage"
            },
            
        ],
        "progress_text": " fetching memory usage...",
    },
    "Disk_Usage": {
        "command": "df -h",
        "stream": False,
        "sudo": True,
        "procress_result": [
            {
                "search_text": " ",
                "success_text": "🟢 fetched disk usage"
            },
            {
                "search_text": "",
                "success_text": "🔴 failed to fetched disk usage"
            },
            
        ],
        "progress_text": " checking disk usage...",
    },
    "CPU_Usage": {
        "command": "top -bn1 | head -15",
        "stream": False,
        "sudo": True,
        "procress_result": [
            {
                "search_text": " ",
                "success_text": "🟢 fetched cpu usage"
            },
            {
                "search_text": "",
                "success_text": "🔴 failed fetched cpu usage"
            },
            
        ],
        "progress_text": " fetching cpu usage...",
    },
    "Check Errors": {
        "command": "grep ERROR ~/liferay/logs/catalina.out",
        "stream": False
    },
    "Last 10 Lines": {
        "command": "tail -10 ~/liferay/logs/catalina.out",
        "stream": False
    },
}