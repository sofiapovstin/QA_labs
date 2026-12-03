import subprocess
import time
import paramiko
import pytest

SERVER_IP = '127.0.0.1'
USERNAME = 'student'
PASSWORD = '1234'


@pytest.fixture(scope='function')
def server():
    """Setup: запускає iperf3-сервер по SSH. Teardown: закриває SSH-сесію."""
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    error_serv = ''

    try:
        ssh.connect(
            hostname=SERVER_IP,
            username=USERNAME,
            password=PASSWORD,
            timeout=5,
        )
        # ssh.exec_command('iperf3 -s -1')
        time.sleep(0.5)
    except Exception as exc:
        error_serv = str(exc)

    yield error_serv

    try:
        ssh.exec_command('pkill -f "iperf3 -s"')
    except Exception:
        pass
    ssh.close()


@pytest.fixture(scope='function')
def client(server):
    """Запускає iperf3-клієнт через subprocess та повертає (stdout, stderr, error_serv)."""
    process = subprocess.Popen(
        ['iperf3', '-c', SERVER_IP],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = process.communicate()
    return stdout, stderr, server
