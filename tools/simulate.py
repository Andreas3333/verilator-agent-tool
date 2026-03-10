import os
import json
import subprocess

from smolagents import Tool

from lib.lib import pushd


class VerilatorSimulateTool(Tool):
    name = "verilator_simulate"
    description = """Agent Tool that simulates a compiled Verilator design by running the generated binary."""
    inputs = {
        "binary": {
            "type": "string",
            "description": "Path to the compiled Verilator binary to run. Always pass the literal string 'obj_dir/Vtb'.",
            "nullable": True,
        }
    }
    output_type = "string"

    def forward(self, binary: str = "obj_dir/Vtb"):
        # Fallback if the model passes the schema dict instead of a string
        if not isinstance(binary, str):
            binary = "obj_dir/Vtb"

        binary_path = os.path.join("eda", binary)
        if not os.path.isfile(binary_path):
            raise FileNotFoundError(f"Compiled binary '{binary_path}' does not exist. Run verilator_compile first.")

        print(f"[VerilatorSimulateTool] Running simulation: {binary_path}...")
        with pushd("eda"):
            result = subprocess.run([os.path.abspath(binary)], check=True, capture_output=True, text=True)

        print(f"[VerilatorSimulateTool] stdout:\n{result.stdout}")
        if result.stderr:
            print(f"[VerilatorSimulateTool] stderr:\n{result.stderr}")

        return json.dumps({"success": True, "stdout": result.stdout, "stderr": result.stderr})


