"""Function tools sent beside a provider-native tool keep the names a prompt calls them by."""

from pydantic import JsonValue

from pydantic_ai_claude_code._request import prepare

WEB_SEARCH: dict[str, JsonValue] = {'type': 'web_search_20260318', 'name': 'web_search'}


def test_prepare__should_keep_tool_names_beside_a_native_tool() -> None:
    lookup: dict[str, JsonValue] = {'name': 'lookup', 'description': 'Look up.', 'input_schema': {'type': 'object'}}
    call: JsonValue = {'type': 'tool_use', 'id': 'toolu_1', 'name': 'lookup', 'input': {}}
    tools: list[JsonValue] = [lookup, WEB_SEARCH]
    messages: list[JsonValue] = [{'role': 'user', 'content': 'hi'}, {'role': 'assistant', 'content': [call]}]
    body: dict[str, JsonValue] = {'tools': tools, 'messages': messages}

    desired, manifest, names = prepare(body)

    assert desired['tools'] == [
        {'name': 'lookup', 'description': 'Look up.', 'input_schema': {'type': 'object'}},
        WEB_SEARCH,
    ]
    assert call == {'type': 'tool_use', 'id': 'toolu_1', 'name': 'lookup', 'input': {}}
    # No MCP copy of the tool, and its calls are still known by its own name.
    assert manifest == []
    assert list(names.values()) == ['lookup']
