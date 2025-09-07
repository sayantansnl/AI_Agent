import os
from .config import *
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    
    working_directory_absolute_path = os.path.abspath(working_directory)
    relative_path = os.path.join(working_directory, file_path)
    full_path = os.path.abspath(relative_path)

    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    if working_directory_absolute_path not in full_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    file = open(full_path, "r")
    content = file.read()

    if len(content) > CHARACTER_LIMIT:
        return f'{content[:CHARACTER_LIMIT]}... [...File "{file_path}" truncated at {CHARACTER_LIMIT} characters]'
    
    return content
