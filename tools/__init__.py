from .file import file_size_line, file_size_byte, file_read_full, file_read_line, file_find_all, file_write_full
from .cmd import system_command
from .parse import get_tool_calls

from typing import Callable

file_read_tools: dict[str, Callable] = {
    "file_size_line": file_size_line,
    "file_size_byte": file_size_byte,
    "file_read_full": file_read_full,
    "file_read_line": file_read_line,
    "file_find_all": file_find_all,
}

file_write_tools: dict[str, Callable] = {
    "file_write_full": file_write_full,
}

system_tools: dict[str, Callable] = {
    "system_command": system_command,
}

file_tools = file_read_tools | file_write_tools
all_tools = file_tools | system_tools


__all__ = [
    "file_read_tools",
    "file_write_tools",
    "system_tools",
    "file_tools",
    "all_tools",
    "get_tool_calls",
]
