import time

def execute_bytecode(bytecode):

    start = time.perf_counter()

    memory = {}
    output = []
    instructions = 0

    for instruction in bytecode:

        instructions += 1

        op = instruction[0]

        if op == "STORE":

            memory[instruction[1]] = eval(
                instruction[2],
                {},
                memory
            )

        elif op == "PRINT":

            output.append(
                str(
                    eval(
                        instruction[1],
                        {},
                        memory
                    )
                )
            )

    end = time.perf_counter()

    return {
        "output": "\n".join(output),
        "time": round(end - start, 6),
        "instructions": instructions
    }