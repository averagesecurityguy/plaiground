import json

from ollama import ChatResponse

def get_tool_calls(resp: ChatResponse) -> list(object):
	tools = []
	content = resp.message.content

	if content.startswith("```json\n") and content.endswith("\n```"):
		content = content.lstrip("```json\n")
		content = content.rstrip("\n```")

		try:
			tool = json.loads(content.strip())
			if (tool.get('name') is not None) and (tool.get('arguments') is not None):
				tools.append(tool)
		except ValueError as e:
			print(e)
			print(f"Expected a tool call but received: {content}")

	if resp.message.tool_calls is not None:
		tools.extend(resp.message.tool_calls)

	return tools
