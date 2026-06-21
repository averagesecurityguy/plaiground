import subprocess
import shlex

#-----------------------------------------------------------------------------
# Define global variables
#-----------------------------------------------------------------------------
ALLOWED = [
    'pwd',
    'cat',
    'grep',
    'ls',
    'find',
    'head',
    'wc',
    'tail',
    'git'
]

def system(call: str) -> str:
    """Execute system commands

    Executes the given string using the subprocess.run method. Only
    specific system commands are allowed. All other commands will return a
    Command Unavailable error.
  
    Args:
        call: The full command to run

    Returns:
        The results of the command including stdout and stderr
    """
    # Split the command on | and verify each piped command is allowed.
    cmds = call.split('|')

    for cmd in cmds:
        split = shlex.split(cmd)
        if split[0] not in ALLOWED:
            return "Error: Command Unavailable"

    resp = subprocess.run(call, shell=True, timeout=30, capture_output=True, text=True)

    return resp.stdout