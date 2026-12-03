import subprocess
import parser

server_ip = '127.0.0.1'


def client(server_ip: str) -> tuple[str, str]:
    process = subprocess.Popen(
        ['iperf3', '-c', server_ip],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = process.communicate()
    return stdout, stderr


if __name__ == '__main__':
    result, error = client(server_ip)

    if error:
        print(f'Помилка підключення:\n{error}')
    else:
        result_list = parser.parser(result)
        passed = [v for v in result_list if v['Transfer'] > 2 and v['Bitrate'] > 20]
        print(f'Усього інтервалів: {len(result_list)}. Пройшли перевірку (Transfer > 2 та Bitrate > 20): {len(passed)}')
        for value in passed:
            print(value)
