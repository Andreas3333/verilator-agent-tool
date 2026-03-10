# Verilator agent

Use cases - local offline agentic system tool calling - Agentic EDA development

## Set up

- System prerequisites - 

    - Ventilator
    - Python

1. Run the setup script

```bash
./setup
source verilator-agent-tool/bin/activate
```

2. Start the simulation agent:

```bash
# (make sure above venv is sourced)
sim-agent
# (check the help menu for help)
```

## Example prompts and workflow

Prompt:

"Please compile the testbench and design files specified in test.f using Verilator and then simulate the design using Verilator. Let me know if the simulation was successful."

And recompile and simulation:

"Recompile and simulate"
