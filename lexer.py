import re

def tokenize(code):
    """
    Converts source code into tokens.
    """

    pattern = r'\w+|[=+\-*/()]'

    tokens = re.findall(pattern, code)

    return tokens