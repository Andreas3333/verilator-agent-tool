import os
import json
import subprocess

from smolagents import Tool

from lib.lib import pushd

class VerilatorCompileTool(Tool):
    name = "verilator_compile"
    description = """Agent Tool that compiles SystemVerilog testbench and design code using Verilator."""
    inputs = {
        "f_file": {
            "type": "string",
            "description": "Path to the .f file listing SystemVerilog sources. Always pass the literal string 'eda/test.f'.",
            "nullable": True
        }
    }
    output_type = "boolean"

    def forward(self, f_file: str = "test.f"):
        # Fallback if the model passes the schema dict instead of a string
        if not isinstance(f_file, str):
            f_file = "test.f"
        if not os.path.isfile(f_file):
            raise FileNotFoundError(f"{f_file} does not exist.")
        if not f_file.endswith(".f"):
            raise ValueError(f"{f_file} is not a .f file.")
        if not os.path.isabs(f_file):
            f_file = os.path.abspath(f_file)
        
        result = subprocess.run(["which", "verilator"], check=True, capture_output=True, text=True)
        if result.returncode != 0:
            raise EnvironmentError("Verilator is not installed or not in PATH. Install Verilator to use this tool.")
        
        print(f"[VerilatorCompileTool] Compiling {f_file} using Verilator...")
        with pushd("eda"):
            result = subprocess.run(["verilator", "-Wall", "--binary", "-j", "0", "-f", f_file, "--top", "tb"], check=True, capture_output=True, text=True)

        print(f"[VerilatorCompileTool] stdout:\n{result.stdout}")
        if result.stderr:
            print(f"[VerilatorCompileTool] stderr:\n{result.stderr}")
        return json.dumps({"success": True, "stdout": result.stdout, "stderr": result.stderr})


