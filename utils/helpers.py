"""Helper utilities."""
import os
from typing import List


def find_python_files(directory: str) -> List[str]:
    """Find all Python files in directory."""
    python_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".py"):
                python_files.append(os.path.join(root, file))
    return python_files


def format_file_path(path: str) -> str:
    """Format file path for display."""
    return path.replace("\\", "/")


def ensure_dir(directory: str):
    """Ensure directory exists."""
    os.makedirs(directory, exist_ok=True)


def get_severity_color(severity: str) -> str:
    """Get color code for severity level."""
    colors = {
        "CRITICAL": "#8B0000",
        "HIGH": "#FF0000",
        "MEDIUM": "#FFA500",
        "LOW": "#FFD700"
    }
    return colors.get(severity.upper(), "#808080")


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max length."""
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."
