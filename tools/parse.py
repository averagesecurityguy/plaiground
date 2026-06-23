import json

from typing import Optional

from ollama import ChatResponse, Message

def parse_content(content: Optional[str]) -> Optional[Message.ToolCall]:
    call: Optional[Message.ToolCall] = None

    if content is None:
        return call

    if content.startswith("```json\n") and content.endswith("\n```"):
        content = content.lstrip("```json\n")
        content = content.rstrip("\n```")

        try:
            tool = json.loads(content.strip())
            if (tool.get("name") is not None) and (tool.get("arguments") is not None):
                func = Message.ToolCall.Function(name=tool["name"], arguments=tool["arguments"])
                call = Message.ToolCall(function=func)

        except ValueError as e:
            print(e)
            print(f"Expected a tool call but received: {content}")

    return call


def get_tool_calls(resp: ChatResponse) -> list[Message.ToolCall]:
    calls: list[Message.ToolCall] = []

    if resp.message.content is not None:
        call = parse_content(resp.message.content)
        if call is not None:
            calls.append(call)

    if resp.message.tool_calls is not None:
        calls.extend(resp.message.tool_calls)

    return calls
