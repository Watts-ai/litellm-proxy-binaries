import sys
import os
import multiprocessing
import uvicorn
from litellm.proxy.proxy_cli import run_server

if __name__ == "__main__":
    # LiteLLM patches to support static executable
    multiprocessing.freeze_support()
    os.environ["UVICORN_LOOP"] = "asyncio"
    
    original_run = uvicorn.run
    def patched_run(*args, **kwargs):
        kwargs["loop"] = "asyncio"
        return original_run(*args, **kwargs)
    uvicorn.run = patched_run
    
    # Apply user-defined patches
    patch_path = os.environ.get("PATCH_PATH")
    if patch_path:
        with open(patch_path, "r", encoding="utf-8") as f:
            exec(f.read(), globals())

    # Start up LiteLLM
    run_server()
