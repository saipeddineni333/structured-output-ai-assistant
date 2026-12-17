"""Async streaming simulation."""
import asyncio
from collections.abc import AsyncIterator

async def simulated_stream(chunks=None, interrupt_after=None) -> AsyncIterator[str]:
    chunks = chunks if chunks is not None else ["Hello ", "from ", "streaming."]
    for index, chunk in enumerate(chunks):
        if interrupt_after is not None and index >= interrupt_after:
            raise ConnectionError("Stream interrupted during response.")
        await asyncio.sleep(0)
        yield chunk

async def collect_stream(chunks=None, interrupt_after=None) -> str:
    collected = []
    async for chunk in simulated_stream(chunks, interrupt_after):
        collected.append(chunk)
    return "".join(collected)
