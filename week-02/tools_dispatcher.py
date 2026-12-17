"""Allow-list based function/tool dispatcher."""
def get_weather(city: str) -> str:
    return f"Sample weather lookup for {city}"

TOOL_REGISTRY = {"get_weather": get_weather}

def dispatch_tool(name: str, arguments: dict) -> str:
    function = TOOL_REGISTRY.get(name)
    if function is None:
        raise ValueError(f"Unknown tool name: {name}")
    if name == "get_weather":
        city = arguments.get("city")
        if not isinstance(city, str) or not city.strip():
            raise ValueError("get_weather requires a non-empty city.")
        return function(city.strip())
    raise ValueError(f"Tool is not permitted: {name}")
