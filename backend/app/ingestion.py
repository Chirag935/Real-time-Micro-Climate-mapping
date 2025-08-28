import aiohttp
import asyncio
import cv2
import numpy as np
from .cv_pipeline import detect_sunlight, detect_rain, detect_wind

async def fetch_image(session, url):
    async with session.get(url) as resp:
        img_bytes = await resp.read()
        img_array = np.asarray(bytearray(img_bytes), dtype=np.uint8)
        img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
        return img

async def process_webcams(webcam_urls):
    async with aiohttp.ClientSession() as session:
        prev_images = {}
        while True:
            for url in webcam_urls:
                img = await fetch_image(session, url)
                sunlight = detect_sunlight(img)
                rain = detect_rain(img)
                wind = False
                if url in prev_images:
                    wind = detect_wind(prev_images[url], img)
                prev_images[url] = img
                print(f"{url}: Sunlight={sunlight}, Rain={rain}, Wind={wind}")
            await asyncio.sleep(10)  # Poll interval
