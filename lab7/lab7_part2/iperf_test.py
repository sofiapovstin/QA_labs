import parser


class TestSuite:
    def test_iperf3_client_connection(self, client):
        stdout, error, error_serv = client
        print('\n  > Received from fixture client is: {}'.format(stdout))

        assert not error_serv, f'Помилка SSH/сервера: {error_serv}'
        assert not error

        intervals = parser.parser(stdout)
        assert len(intervals) > 0, 'Не отримано інтервалів трафіку'

        for value in intervals:
            assert value['Transfer'] > 2 and value['Bitrate'] > 20
