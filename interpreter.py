import time

def run_interpreter(code):

    start = time.perf_counter()

    variables = {}
    outputs = []

    for line in code.split("\n"):

        line = line.strip()

        if not line:
            continue

        if "=" in line and not line.startswith("print"):

            var, expr = line.split("=")

            variables[var.strip()] = eval(
                expr.strip(),
                {},
                variables
            )

        elif line.startswith("print"):

            expr = line[6:-1]

            outputs.append(
                str(eval(expr, {}, variables))
            )

    end = time.perf_counter()

    return {
        "output": "\n".join(outputs),
        "time": round(end - start, 6)
    }