def compile_code(code):

    bytecode = []

    for line in code.split("\n"):

        line = line.strip()

        if not line:
            continue

        if "=" in line and not line.startswith("print"):

            var, expr = line.split("=")

            bytecode.append(
                (
                    "STORE",
                    var.strip(),
                    expr.strip()
                )
            )

        elif line.startswith("print"):

            expr = line[6:-1]

            bytecode.append(
                (
                    "PRINT",
                    expr
                )
            )

    return bytecode