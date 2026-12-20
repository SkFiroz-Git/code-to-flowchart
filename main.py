import ast
import tkinter as tk
from tkinter import filedialog, messagebox
from graphviz import Digraph

class FlowchartVisitor(ast.NodeVisitor):
    def _init_(self):
        self.dot = Digraph(comment='Flowchart', format='png')
        self.dot.attr(rankdir='TB')  # Top to Bottom layout for nice flow
        self.node_count = 0
        self.prev = None

    def add_node(self, label, shape='box', style='filled', fillcolor='lightblue'):
        name = str(self.node_count)
        self.dot.node(name, label, shape=shape, style=style, fillcolor=fillcolor)
        self.node_count += 1
        return name

    def connect(self, from_node, to_node, label='', color='black'):
        self.dot.edge(from_node, to_node, label=label, color=color)

    def visit_Module(self, node):
        start = self.add_node('Start 🚀', 'oval', 'filled', 'lightgreen')
        self.prev = start
        self.generic_visit(node)
        end = self.add_node('End 🏁', 'oval', 'filled', 'lightgreen')
        self.connect(self.prev, end)
        return self.dot  # Return the graph for rendering

    def visit_Assign(self, node):
        label = ast.unparse(node) + ' 📝'
        n = self.add_node(label)
        self.connect(self.prev, n)
        self.prev = n

    def visit_Expr(self, node):
        label = ast.unparse(node) + ' 📤'  # For prints or calls
        n = self.add_node(label)
        self.connect(self.prev, n)
        self.prev = n

    def visit_If(self, node):
        cond = self.add_node('If ' + ast.unparse(node.test) + ' ❓', 'diamond', 'filled', 'yellow')
        self.connect(self.prev, cond)
        # True branch
        true_start = self.add_node('', 'point')  # Invisible merge point
        self.connect(cond, true_start, 'Yes ✅', 'green')
        self.prev = true_start
        for stmt in node.body:
            self.visit(stmt)
        true_end = self.prev
        # False branch
        false_start = self.add_node('', 'point')
        self.connect(cond, false_start, 'No ❌', 'red')
        self.prev = false_start
        for stmt in node.orelse:
            self.visit(stmt)
        false_end = self.prev
        # Merge branches
        merge = self.add_node('', 'point')
        self.connect(true_end, merge)
        self.connect(false_end, merge)
        self.prev = merge

    def visit_While(self, node):
        cond = self.add_node('While ' + ast.unparse(node.test) + ' 🔄', 'diamond', 'filled', 'yellow')
        self.connect(self.prev, cond)
        body_start = self.add_node('', 'point')
        self.connect(cond, body_start, 'Yes ✅', 'green')
        self.prev = body_start
        for stmt in node.body:
            self.visit(stmt)
        self.connect(self.prev, cond)  # Loop back
        exit = self.add_node('', 'point')
        self.connect(cond, exit, 'No ❌', 'red')
        self.prev = exit

    def visit_For(self, node):
        label = 'For ' + ast.unparse(node.target) + ' in ' + ast.unparse(node.iter) + ' 🔄'
        cond = self.add_node(label, 'diamond', 'filled', 'yellow')
        self.connect(self.prev, cond)
        body_start = self.add_node('', 'point')
        self.connect(cond, body_start, 'Next ➡', 'green')
        self.prev = body_start
        for stmt in node.body:
            self.visit(stmt)
        self.connect(self.prev, cond)  # Loop back
        exit = self.add_node('', 'point')
        self.connect(cond, exit, 'End ❌', 'red')
        self.prev = exit

    def visit_Call(self, node):
        label = ast.unparse(node) + ' 📞'
        n = self.add_node(label)
        self.connect(self.prev, n)
        self.prev = n

# GUI with Tkinter
def generate_flowchart():
    code = code_text.get("1.0", tk.END).strip()
    if not code:
        messagebox.showerror("Error", "Please paste some code!")
        return

    try:
        tree = ast.parse(code)
        visitor = FlowchartVisitor()
        dot = visitor.visit(tree)
        file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", ".png"), ("All files", ".*")])
        if file_path:
            dot.render(filename=file_path[:-4], format='png', cleanup=True)  # Render to PNG
            messagebox.showinfo("Success", f"Flowchart saved to {file_path}")
    except SyntaxError as e:
        messagebox.showerror("Error", f"Invalid Python code: {e}")
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong: {e}")

# Create GUI Window
root = tk.Tk()
root.title("Code-to-Flowchart Visualizer")
root.geometry("600x400")

label = tk.Label(root, text="Paste your Python code below:")
label.pack(pady=10)

code_text = tk.Text(root, height=15, width=70)
code_text.pack()

button = tk.Button(root, text="Generate Flowchart", command=generate_flowchart)
button.pack(pady=10)

root.mainloop()
