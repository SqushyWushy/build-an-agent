import os

from config import MAX_CHARS  # Gives us Python's tools for working with file and folder addresses.


# First input: where we're allowed to look. Second input: what we're asking for.
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # If you run this from build-an-agent, "calculator" becomes the full address
        # ending in /build-an-agent/calculator. This doesn't check if it exists.
        working_dir_abs = os.path.abspath(working_directory)
    
        # In the test below, "." means "stay here." join adds "/." to the address,
        # and normpath removes it. The address still points to calculator itself.
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    
        # For ".", the two addresses match. If you ask for "/bin/cat" instead,
        # that's already a full address, and the two addresses only share "/".
        shared_path = os.path.commonpath([working_dir_abs, target_file])
    
        # If the shared part isn't the whole calculator address, stop here.
        if shared_path != working_dir_abs:
            # Show what the caller asked for, like "/bin/cat".
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file, "r", encoding="utf-8") as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                
        return content
                
    except Exception as error:
        return f"Error: {error}"


# Run the function and show what came back. With ".", you'll see calculator's address.
# print(get_file_content("calculator", "main.py"))

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file inside the working directory",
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
