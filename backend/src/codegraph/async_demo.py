import asyncio
import tempfile
import time
from pathlib import Path

from codegraph.async_cloner import clone_many
from codegraph.cloner import clone_repo

URLS = [
    "https://github.com/pallets/click",
    "https://github.com/pallets/flask",
]

start = time.perf_counter()
for url in URLS:
    clone_repo(url, Path(tempfile.mkdtemp()))
print(f"One after another: {time.perf_counter() - start:.1f} s")

start = time.perf_counter()
asyncio.run(clone_many(URLS))
print(f"At the same time: {time.perf_counter() - start:.1f} s")
