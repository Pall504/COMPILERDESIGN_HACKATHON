def parse(tokens):
    """
    Creates a simple AST representation.
    """

    ast = {
        "type": "Program",
        "tokens": tokens
    }

    return ast