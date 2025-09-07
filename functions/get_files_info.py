import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    content_list_string = ""
    
    working_directory_absolute_path = os.path.abspath(working_directory)
    relative_path = os.path.join(working_directory, directory)
    full_path = os.path.abspath(relative_path)

    if not os.path.isdir(full_path):
        return f'Error: {directory} is not a directory'

    if working_directory_absolute_path not in full_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    content_list = os.listdir(full_path)

    for x in content_list:
        content_list_string += f'- {x}: file_size={os.path.getsize(os.path.join(full_path, x))} bytes, is_dir={os.path.isdir(os.path.join(full_path, x))}\n'

    return content_list_string

