import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["directory"],
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try :
        
        if not os.path.isdir(os.path.join(working_directory, directory)) :
            return f'Error: "{directory}" is not a directory'
            
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if(not valid_target_dir) :
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        res = ['Result for current directory:']
        for file in os.listdir(target_dir):
            path = target_dir + '/' + file
            name = file
            is_dir = os.path.isdir(path)
            size = os.path.getsize(path)

            res.append(f"  - {name}: file_size={size} bytes, is_dir={is_dir}")
        
        return '\n'.join(res)
    
    except Exception as e: 
        return f'Error: {e}'


    

