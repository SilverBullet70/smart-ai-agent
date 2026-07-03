import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        if not os.path.isfile(os.path.join(working_directory, file_path)) :
            return f'Error: "{file_path}" does not exist or is not a regular file'
                
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if(not valid_target_file) :
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not target_file.endswith(".py") :
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args is not None :
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=working_dir_abs,              # set working directory
            stdout=subprocess.PIPE,      # capture stdout
            stderr=subprocess.PIPE,      # capture stderr
            text=True,                   # decode to strings
            timeout=30                  # 30s timeout
        )

        output = ""
        if result.returncode != 0 :
            output += f"Process exited with code {result.returncode}\n"
        if len(result.stdout) == 0 and len(result.stderr) == 0 :
            output += "No output produced\n"
        else:
            if len(result.stdout) != 0 :
                output += f"STDOUT: {result.stdout}\n"
            if len(result.stderr) != 0 :
                output += f"STDERR: {result.stderr}\n"

        return output
    except Exception as e: 
        return f"Error: executing Python file: {e}"