import argparse
from smolagents import ToolCallingAgent, TransformersModel, GradioUI

from tools.compile import VerilatorCompileTool
from tools.simulate import VerilatorSimulateTool

# model_id = "meta-llama/Llama-3.2-3B-Instruct"
model_id = "HuggingFaceTB/SmolLM2-1.7B-Instruct"

parser = argparse.ArgumentParser(
    description="""
    Verilator Agent CLI and UI for compiling and simulating SystemVerilog designs using Verilator.

    Run as a cli or local offline web app.
    """,
    formatter_class=argparse.RawDescriptionHelpFormatter,
    prog="sim-agent",
)
parser.add_argument("--mode", type=str, default="cli", help="Run mode (cli, gui), default is cli")

verilator_compile_tool = VerilatorCompileTool()
verilator_simulate_tool = VerilatorSimulateTool()

model = TransformersModel(model_id=model_id, device_map="mps")
agent = ToolCallingAgent(
    tools=[
        verilator_compile_tool,
        verilator_simulate_tool
    ],
    model=model,
    add_base_tools=True,
    max_steps=2,
)

 
def main(args):
    if args.mode == "cli":
        prompt = input("Enter your prompt for the Verilator Agent (q to quit) >>> ")
        while prompt.lower() != "q":
            result = agent.run(prompt, max_steps=2)
            print("Agent Result:", result)
            prompt = input("Enter your prompt for the Verilator Agent (q to quit) >>> ")

    elif args.mode == "gui":
        GradioUI(agent).launch(share=False)
    else:
        raise Exception("Specify a valid run mode (cli, gui)")


if __name__ == "__main__":
    args = parser.parse_args()
    main(args)
