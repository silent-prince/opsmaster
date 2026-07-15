from ssh_manager import SSHManager

ssh = SSHManager()

status, msg = ssh.connect(
    "localhost",
    "vikas",
    input("Password: ")
)

print(status)
print(msg)

if status:
    print(
        ssh.execute("hostname")
    )

    print(
        ssh.execute("pwd")
    )

    ssh.disconnect()
