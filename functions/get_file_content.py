import os

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the content of a specified file relative to the working directory, truncating if it exceeds the maximum character limit",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}

from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        if not os.path.isfile(os.path.join(working_directory, file_path)) :
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if(not valid_target_file) :
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        with open(target_file, "r") as f:
            file_content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content
    except Exception as e: 
        return f'Error: {e}'
    
        