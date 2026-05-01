import os
import shutil
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("file-manager")


@mcp.tool()
def list_files(directory: str = ".") -> list[str]:
    """
    List all files and directories in the specified directory.
    
    Args:
        directory: The directory path to list. Defaults to current directory.
        
    Returns:
        list[str]: A list of filenames in the directory
    """
    try:
        path = Path(directory)
        if not path.exists():
            return [f"Error: Directory '{directory}' does not exist"]
        if not path.is_dir():
            return [f"Error: '{directory}' is not a directory"]
        
        return [str(item.name) for item in path.iterdir()]
    except Exception as e:
        return [f"Error: {str(e)}"]


@mcp.tool()
def create_directory(directory: str) -> str:
    """
    Create a new directory.
    
    Args:
        directory: The path of the directory to create.
        
    Returns:
        str: Success message or error message
    """
    try:
        Path(directory).mkdir(parents=True, exist_ok=True)
        return f"Directory '{directory}' created successfully"
    except Exception as e:
        return f"Error creating directory: {str(e)}"


@mcp.tool()
def delete_file(file_path: str) -> str:
    """
    Delete a file.
    
    Args:
        file_path: The path of the file to delete.
        
    Returns:
        str: Success message or error message
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return f"Error: File '{file_path}' does not exist"
        if path.is_dir():
            return f"Error: '{file_path}' is a directory, use delete_directory instead"
        
        path.unlink()
        return f"File '{file_path}' deleted successfully"
    except Exception as e:
        return f"Error deleting file: {str(e)}"


@mcp.tool()
def delete_directory(directory: str) -> str:
    """
    Delete a directory and all its contents.
    
    Args:
        directory: The path of the directory to delete.
        
    Returns:
        str: Success message or error message
    """
    try:
        path = Path(directory)
        if not path.exists():
            return f"Error: Directory '{directory}' does not exist"
        if not path.is_dir():
            return f"Error: '{directory}' is not a directory"
        
        shutil.rmtree(directory)
        return f"Directory '{directory}' deleted successfully"
    except Exception as e:
        return f"Error deleting directory: {str(e)}"


@mcp.tool()
def read_file(file_path: str) -> str:
    """
    Read the contents of a file.
    
    Args:
        file_path: The path of the file to read.
        
    Returns:
        str: The contents of the file or error message
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return f"Error: File '{file_path}' does not exist"
        if not path.is_file():
            return f"Error: '{file_path}' is not a file"
        
        return path.read_text(encoding='utf-8')
    except Exception as e:
        return f"Error reading file: {str(e)}"


@mcp.tool()
def write_file(file_path: str, content: str) -> str:
    """
    Write content to a file.
    
    Args:
        file_path: The path of the file to write.
        content: The content to write to the file.
        
    Returns:
        str: Success message or error message
    """
    try:
        path = Path(file_path)
        path.write_text(content, encoding='utf-8')
        return f"Content written to '{file_path}' successfully"
    except Exception as e:
        return f"Error writing file: {str(e)}"


@mcp.tool()
def copy_file(source: str, destination: str) -> str:
    """
    Copy a file from source to destination.
    
    Args:
        source: The path of the source file.
        destination: The path of the destination file.
        
    Returns:
        str: Success message or error message
    """
    try:
        source_path = Path(source)
        if not source_path.exists():
            return f"Error: Source '{source}' does not exist"
        if not source_path.is_file():
            return f"Error: '{source}' is not a file"
        
        destination_path = Path(destination)
        shutil.copy2(source, destination)
        return f"File copied from '{source}' to '{destination}' successfully"
    except Exception as e:
        return f"Error copying file: {str(e)}"


@mcp.tool()
def move_file(source: str, destination: str) -> str:
    """
    Move a file from source to destination.
    
    Args:
        source: The path of the source file.
        destination: The path of the destination file.
        
    Returns:
        str: Success message or error message
    """
    try:
        source_path = Path(source)
        if not source_path.exists():
            return f"Error: Source '{source}' does not exist"
        
        shutil.move(source, destination)
        return f"File moved from '{source}' to '{destination}' successfully"
    except Exception as e:
        return f"Error moving file: {str(e)}"


@mcp.tool()
def file_exists(file_path: str) -> bool:
    """
    Check if a file or directory exists.
    
    Args:
        file_path: The path to check.
        
    Returns:
        bool: True if exists, False otherwise
    """
    return Path(file_path).exists()


@mcp.tool()
def get_file_size(file_path: str) -> int:
    """
    Get the size of a file in bytes.
    
    Args:
        file_path: The path of the file.
        
    Returns:
        int: The size of the file in bytes, or -1 on error
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return -1
        if not path.is_file():
            return -1
        
        return path.stat().st_size
    except Exception as e:
        return -1


if __name__ == "__main__":
    mcp.run(transport="stdio")