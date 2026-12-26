from app import create_app
import gradio as gr
import sys

# Redirect stdout to capture print
from io import StringIO
old_stdout = sys.stdout
sys.stdout = mystdout = StringIO()

try:
    demo = create_app()
    if isinstance(demo, gr.Blocks):
        print("Successfully instantiated Gradio Blocks.")
    else:
        print("Object is not a gr.Blocks instance.")
        sys.exit(1)
except Exception as e:
    print(f"Failed to instantiate: {e}")
    sys.exit(1)
finally:
    sys.stdout = old_stdout
    print(mystdout.getvalue())
