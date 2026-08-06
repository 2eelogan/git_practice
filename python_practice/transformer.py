def _normalize_line(line):
    return line.strip().upper()

def transform_lines(lines):
    return [_normalize_line(line) for line in lines]
