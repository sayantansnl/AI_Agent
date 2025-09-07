import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    
    working_directory_absolute_path = os.path.abspath(working_directory)
    relative_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(relative_path)

    if working_directory_absolute_path not in full_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        prog = subprocess.run(
            args=["python", full_path] + args,
            timeout=30,
            cwd=working_directory_absolute_path,
            check=True,
            capture_output=True,
            text=True,
        )

        return f"STDOUT:{prog.stdout}, STDERR:{prog.stderr}"
        
    except subprocess.CalledProcessError as e:
        return f"Error: executing Python file: {e} - exit code: {e.returncode}"
