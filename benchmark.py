import requests
import aiohttp
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

# --- Test URLs (100 same URLs for demo) ---
URLS = ["https://en.wikipedia.org/wiki/Web_scraping"] * 100

# --- 1. Synchronous ---
def fetch_sync(url):
    return requests.get(url).text

def run_sync():
    start = time.time()
    for url in URLS:
        fetch_sync(url)
    end = time.time()
    print(f"Synchronous: {end - start:.2f} seconds")

# --- 2. Multithreading ---
def run_multithread():
    start = time.time()
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(fetch_sync, URLS)
    end = time.time()
    print(f"Multithreading: {end - start:.2f} seconds")

# --- 3. Asynchronous ---
async def fetch_async(session, url):
    async with session.get(url) as resp:
        return await resp.text()

async def run_async():
    start = time.time()
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_async(session, url) for url in URLS]
        await asyncio.gather(*tasks)
    end = time.time()
    print(f"Asynchronous: {end - start:.2f} seconds")

# --- Run All ---
if __name__ == "__main__":
    run_sync()
    run_multithread()
    asyncio.run(run_async())
