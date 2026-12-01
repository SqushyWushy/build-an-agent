import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        shared_path = os.path.commonpath([working_dir_abs, target_file])
        
        if shared_path != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,
        )
        
        lines = []
        
        if result.returncode != 0:
            lines.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            lines.append("No output produced")    

        if result.stdout:
            lines.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            lines.append(f"STDERR:\n{result.stderr}")

        return "\n".join(lines)


        
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file inside the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional arguments to give the Python file",
                },
            },
            "required": ["file_path"],
        },
    },
}


        
