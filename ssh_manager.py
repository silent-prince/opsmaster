import paramiko


class SSHManager:

    def __init__(self):
        self.client = None
        self.connected = False

    def connect(self, host, username, password):
        try:
            self.client = paramiko.SSHClient()
            self.client.set_missing_host_key_policy(
                paramiko.AutoAddPolicy()
            )

            self.client.connect(
                hostname=host,
                username=username,
                password=password
            )

            self.connected = True
            return True, "Connected Successfully"

        except Exception as e:
            self.connected = False
            return False, str(e)

    def disconnect(self):
        if self.client:
            self.client.close()

        self.connected = False
    def run(
        self,
        command,
        sudo=False,
        sudo_password=None
    ):

        if not self.connected:
            return "Not Connected"

        if sudo:
            command = f"sudo -S -p '' {command}"
        stdin, stdout, stderr = self.client.exec_command(command)

        if sudo:
            stdin.write(sudo_password + "\n")
            stdin.flush()
            stdin.channel.shutdown_write()

        exit_code = stdout.channel.recv_exit_status()

        output = stdout.read().decode()
        error = stderr.read().decode()

        return {
            "exit_code": exit_code,
            "stdout": output,
            "stderr": error
        }
    def stream(
        self,
        command,
        sudo=False,
        sudo_password=None
    ):

        if not self.connected:
            yield "Not Connected"
            return

        if sudo:
            command = f"sudo -S -p '' {command}"

        stdin, stdout, stderr = self.client.exec_command(command)

        if sudo:
            stdin.write(sudo_password + "\n")
            stdin.flush()
            stdin.channel.shutdown_write()

        while True:

            line = stdout.readline()

            if line:
                yield line.rstrip()

            elif stdout.channel.exit_status_ready():
                break

        error = stderr.read().decode()

        if error:
            yield error
