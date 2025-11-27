import aiohttp
import aiofiles
import uuid
from pathlib import Path
from config import INSTAGRAM_API, TIKTOK_API

async def save_file(url: str) -> Path:
    filename = Path(f"/tmp/{uuid.uuid4()}.mp4")
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            content = await resp.read()

    async with aiofiles.open(filename, "wb") as f:
        await f.write(content)

    return filename

async def download_instagram(link: str):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(INSTAGRAM_API, data={"q": link}) as resp:
                data = await resp.json()

        video_url = data["medias"][0]["url"]
        return await save_file(video_url)

    except:
        return None

async def download_tiktok(link: str):
    try:
        url = f"{TIKTOK_API}?url={link}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                data = await resp.json()

        video_url = data["data"]["play"]
        return await save_file(video_url)

    except:
        return None
