#!/usr/bin/env python3.14

import textwrap
import json

import planner
import adminer
import developer
import tools

from pathlib import Path

import ollama

#-----------------------------------------------------------------------------
# Define global variables
#-----------------------------------------------------------------------------
CHAT_MODEL = 'llama3.2'
CHAT_OPTIONS = {
    "temperature": 0.7,
    "num_ctx": 16384,
}
EXITS = [
    '/quit',
    '/exit',
    '/bye'
]


#-----------------------------------------------------------------------------
# Chat
#-----------------------------------------------------------------------------
def chat(prompt: str, context: str) -> str:
    messages = []

    # Define our initial messages for this task.
    messages.extend(
        [
            {'role': 'user', 'content': context},
            {'role': 'user', 'content': prompt}
        ]
    )

    response = ollama.chat(
        model=CHAT_MODEL,
        messages=messages,
        options=CHAT_OPTIONS,
        think=False
    )

    return response.message.content


if __name__ == '__main__':
    while True:
        prompt = input('developer > ')
        if prompt in EXITS:
            break

        plan = planner.create_plan(prompt, tools.file_read_tools.values())
        print(plan)

        # Work through all of the tasks in the task list. The result of each
        # task will feed into the next task until all tasks are complete.
        result = ''

        for task in plan['tasks']:
            print(f"{task['name']}...")
            context = f"Goal: {plan['goal']}\nContext: {result}"
            prompt = f"Request:{task['summary']}"

            if task['agent'] == 'sysadmin':
                result = adminer.execute_command(f"{context}\n{prompt}", tools.all_tools.values())
            elif task['agent'] == 'developer':
                result = developer.build(f"{context}\n{prompt}", tools.all_tools.values())
            else:
                result = chat(prompt, context)

        print(result)

