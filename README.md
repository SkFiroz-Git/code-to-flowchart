# Code-to-Flowchart Visualizer

A simple tool that takes Python code as input and generates a visual flowchart showing the logic, loops, conditions, and flow.

## How It Works
1. Paste your code into the GUI.
2. The tool analyzes the code using Python's AST.
3. Generates a flowchart using Graphviz.
4. Export as PNG image.

## Tech Stack
- Python
- Graphviz (for diagrams)
- Tkinter (for GUI)

## Improvements
- Added emojis/icons for better understanding (e.g., ❓ for conditions).
- Colored nodes and labeled edges for precision.
- Handles basic structures: assignments, if, while, for, prints, function calls.

## How to Run
1. Install Python and Graphviz (see setup steps above).
2. Run python main.py in Command Prompt.
3. Paste code and generate.

For Java/C++ support, this can be extended with additional libraries like codeflow-core (for Java) or yFlowGen (for C++), but that's advanced.
