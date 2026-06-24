import streamlit as st
import pandas as pd
import plotly.express as px
import time

from lexer import tokenize
from parser import parse
from interpreter import run_interpreter
from compiler import compile_code
from vm import execute_bytecode
from profiler import memory_usage

st.set_page_config(
    page_title="CompilerScope AI",
    layout="wide"
)

st.title("🚀 CompilerScope AI")
st.subheader(
    "Interpreter vs Compiler Profiler"
)

sample_program = """a=10
b=20
c=a+b
print(c)"""

code = st.text_area(
    "Enter Program",
    sample_program,
    height=250
)

if st.button("Run Program"):

    # Lexing

    start = time.perf_counter()
    tokens = tokenize(code)
    lex_time = time.perf_counter() - start

    # Parsing

    start = time.perf_counter()
    ast = parse(tokens)
    parse_time = time.perf_counter() - start

    # Interpreter

    interpreter_result = run_interpreter(code)

    # Compilation

    start = time.perf_counter()
    bytecode = compile_code(code)
    codegen_time = time.perf_counter() - start

    # VM

    vm_result = execute_bytecode(bytecode)

    mem = memory_usage()

    df = pd.DataFrame(
        {
            "Phase": [
                "Lexing",
                "Parsing",
                "Interpreter Execution",
                "Code Generation",
                "VM Execution"
            ],
            "Time (seconds)": [
                lex_time,
                parse_time,
                interpreter_result["time"],
                codegen_time,
                vm_result["time"]
            ]
        }
    )

    st.subheader("Phase Timings")

    st.dataframe(df)

    fig = px.bar(
        df,
        x="Phase",
        y="Time (seconds)",
        title="Performance Comparison"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("AST")

        st.json(ast)

    with col2:

        st.subheader("Bytecode")

        st.code(bytecode)

    st.subheader("Execution Report")

    st.write(
        {
            "Interpreter Output":
                interpreter_result["output"],

            "VM Output":
                vm_result["output"],

            "Instruction Count":
                vm_result["instructions"],

            "Memory Usage (MB)":
                mem
        }
    )