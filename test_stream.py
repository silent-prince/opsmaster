from ssh_manager import SSHManager

ssh = SSHManager()

status, msg = ssh.connect(
    "localhost",
    "vikas",
    input("Password: ")
)

if status:

    for line in ssh.stream(
        "~/fake_liferay/start.sh"
    ):
        print(line)

    ssh.disconnect()
