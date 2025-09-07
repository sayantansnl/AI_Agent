import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the specified file.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    file = ""

    working_directory_absolute_path = os.path.abspath(working_directory)
    relative_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(relative_path)

    if working_directory_absolute_path not in full_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_path):
        file = open(full_path, "x")
    else: 
        file = open(full_path, "w")
    
    file.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'