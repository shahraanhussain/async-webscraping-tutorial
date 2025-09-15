import asyncio
import aiohttp
from datetime import datetime

urls = [f"https://httpbin.org/get?i={i}" for i in range(1, 101)]

async def fetch(session, url):
    async with session.get(url) as response:                    #async with ensures the connection is cleaned up after use. 
                                                                #session.get(url) sends an HTTP request. 
        print(f"Fetched {url} - Status {response.status}")      #response.status gives the HTTP status code (e.g., 200 = OK).
        return await response.text()                            #await response.text() waits until the full response body is read.

async def main():
    async with aiohttp.ClientSession() as session:      #ClientSession() → Creates one HTTP session that is reused for all requests 
                                                        #(more efficient than making a new session every time).
        tasks = [fetch(session, url) for url in urls]   #tasks = [fetch(session, url) for url in urls] → Creates 100 coroutine objects, 
                                                        #one for each URL.
        results = await asyncio.gather(*tasks)          #asyncio.gather(*tasks) → Runs all those coroutines concurrently and waits 
                                                        #for all of them to finish.
        return results                                  #results will be a list of 100 page contents (strings).

if __name__ == "__main__":
    start = datetime.now() 
    data = asyncio.run(main())                      #asyncio.run(main()) → Creates an event loop, runs the main 
                                                    #coroutine to completion, and then closes the loop.
                                                    #data will contain the results from all 100 URLs.
    print(f"\n✅ Done. Fetched {len(data)} URLs.")
    end = datetime.now()
    print(f"Time taken: {end - start}")