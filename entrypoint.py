import sys
import os
import multiprocessing
import uvicorn
from litellm.proxy.proxy_cli import run_server

if __name__ == "__main__":
    multiprocessing.freeze_support()
    
    os.environ["UVICORN_LOOP"] = "asyncio"
    
    original_run = uvicorn.run
    def patched_run(*args, **kwargs):
        kwargs["loop"] = "asyncio"
        return original_run(*args, **kwargs)
    uvicorn.run = patched_run

    if len(sys.argv) == 1:
        print("Starting LiteLLM Proxy on port 4000...")
        sys.argv.extend(["--port", "4000"])

    run_server()
