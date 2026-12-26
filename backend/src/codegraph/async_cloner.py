import asyncio
import tempfile
from pathlib import Path


async def clone_repo_async(url: str, dest: Path) -> Path:
    process = await asyncio.create_subprocess_exec(
        "git", "clone", "--depth", "1", "--", url, str(dest),
        stdout=asyncio.subprocess.DEVNULL,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        _, stderr = await asyncio.wait_for(process.communicate(), timeout=120)
    except asyncio.TimeoutError:
        process.kill()
        raise
    if process.returncode != 0:
        raise RuntimeError(stderr.decode())
    return dest


async def clone_many(urls: list[str]) -> list[Path]:
    folders = [Path(tempfile.mkdtemp()) for _ in urls]
    jobs = [clone_repo_async(url, folder) for url, folder in zip(urls, folders)]
    return await asyncio.gather(*jobs)
