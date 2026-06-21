from .file import *
from .cmd import *
from .parse import *

file_read_tools = {
	'file_size_line': file_size_line,
    'file_size_byte': file_size_byte,
    'file_read_full': file_read_full,
    'file_read_line': file_read_line,
    'file_find_all': file_find_all,
}

file_write_tools = {
    'file_write_full': file_write_full,
}

all_tools = {
    'file_size_line': file_size_line,
    'file_size_byte': file_size_byte,
    'file_read_full': file_read_full,
    'file_read_line': file_read_line,
    'file_write_full': file_write_full,
    'file_find_all': file_find_all,
    'system': system,
}

__all__ = [
    'file_size_line',
    'file_size_byte',
    'file_read_full',
    'file_read_line',
    'file_write_full',
    'file_find_all',
    'system',
    'all_tools',
    'file_read_tools',
    'file_write_tools',
    'get_tool_calls',
]

