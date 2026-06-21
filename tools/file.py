from pathlib import Path

#-----------------------------------------------------------------------------
# Define the file handling functions
#-----------------------------------------------------------------------------
def file_size_line(name: str) -> int:
    """Return the number of lines in a file.
  
    Args:
        name: The name of a file

    Returns:
        An integer count of the number of lines in the file.
    """
    path = Path(name)

    with open(path, 'r') as fp:
        for count, _ in enumerate(fp, 1):
            pass

    return count


def file_size_byte(name: str) -> int:
    """Return the number of bytes in a file.
  
    Args:
        name: The name of a file

    Returns:
        An integer count of the number of bytes in the file.
    """
    path = Path(name)

    return path.stat().st_size


def file_read_full(name: str) -> str:
    """Read the full contents of a file.
  
    Args:
        name: The name of a file

    Returns:
        A UTF-8 string with the full contents of the file.
    """
    path = Path(name)

    return path.read_text()


def file_read_line(name: str, start: int, end: int) -> str:
    """Read specific lines of a file

    Read the contents of a file beginning at start line and ending at end
    line.
  
    Args:
        name: The name of a file
        start: The line where we should start reading
        end: The line where we should stop reading

    Returns:
        A UTF-8 string with the partial contents of the file.
    """
    lines = []
    path = Path(name)

    with open(path, 'r') as fp:
        for count, line in enumerate(fp):
            if count < start:
                continue
            
            if count >= end:
                break

            lines.append(line)

    return '\n'.join(lines)


def file_write_full(name: str, text: str) -> str:
    """Write text to a file.
  
    Args:
        name: The name of the file
        text: The UTF-8 text to write to the file

    Returns:
        Either the string 'Sucess' or an error message.
    """
    path = Path(name)

    return path.write_text(text)


def file_find_all(glob: str, loc: str = '.') -> list[str]:
    """Find all files that match the given glob in the given dir.
  
    Args:
        glob: A file glob to match
        loc: An optional directory to search in. Defaults to the current
        directory.

    Returns:
        A list of strings representing matching file names.
    """
    fps = []

    for fp in Path(loc).rglob(glob):
        fps.append(str(fp))

    return '\n'.join(fps)
