import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        results = []
        for file in os.listdir(target_dir):
            abs_file = f"{target_dir}/{file}"
            results.append((file, os.path.getsize(abs_file), os.path.isdir(abs_file)))

        output = []
        for result in results:
            output.append(f"- {result[0]}: file_size={result[1]} bytes, is_dir={result[2]}")

        if directory == ".":
            return f"Result for current directory:\n" + "\n".join(output)
        return f"Result for '{directory}' directory:\n" + "\n".join(output)
    except Exception as e:
        return f"Error: {e}"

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
        },
    },
}
