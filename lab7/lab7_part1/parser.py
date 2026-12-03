import re

REGEXP = (
    r'\[\s*\d+\]\s*'
    r'(?P<Interval>\d+\.\d+-\d+\.\d+)\s+sec\s+'
    r'(?P<Transfer>\d+(?:\.\d+)?)\s+(?P<TransferUnit>[KMG]?Bytes)\s+'
    r'(?P<Bitrate>\d+(?:\.\d+)?)\s+(?P<BitrateUnit>[KMG]?bits/sec)\s+'
    r'(?P<Retr>\d+)\s+'
    r'(?P<Cwnd>\d+(?:\.\d+)?)\s+(?P<CwndUnit>[KMG]?Bytes)'
)


def _to_mbytes(value: float, unit: str) -> float:
    if unit == 'KBytes':
        return round(value / 1024, 4)
    if unit == 'GBytes':
        return round(value * 1024, 4)
    return value


def _to_mbits(value: float, unit: str) -> float:
    if unit == 'Kbits/sec':
        return round(value / 1000, 4)
    if unit == 'Gbits/sec':
        return round(value * 1000, 4)
    return value


def parser(output: str) -> list[dict]:
    result = []
    for match in re.finditer(REGEXP, output):
        item = match.groupdict()
        result.append({
            'Interval': item['Interval'],
            'Transfer': _to_mbytes(float(item['Transfer']), item['TransferUnit']),
            'Bitrate': _to_mbits(float(item['Bitrate']), item['BitrateUnit']),
            'Retr': float(item['Retr']),
            'Cwnd': float(item['Cwnd']),
        })
    return result
