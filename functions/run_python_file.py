import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if target_file.split(".")[-1] != "py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]

        if args != None:
            command.extend(args)

        result = subprocess.run(command, capture_output=True, text=True, cwd=working_dir_abs, timeout=30)

        output = ""

        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}"

        if result.stderr == "" and result.stdout == "":
            output += "No output produced"

        if result.stdout != "":
            output += f"STDOUT: {result.stdout}"

        if result.stderr != "":
            output += f"STDERR: {result.stderr}"

        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a pyhton file relative to the working directory, arguments can be given",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to the file, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "list",
                    "description": "Optional, arguments to be passed for the python file, leave empty if no arguments shall be given",
                },
            },
        },
    },
}
