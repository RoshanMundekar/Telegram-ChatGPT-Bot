from fastapi import FastAPI
import threading

import main

app = FastAPI()


def _start_bot():
    # Run aiogram polling in a background thread so FastAPI can serve HTTP requests
    main.executor.start_polling(main.dispatcher, skip_updates=False)


@app.on_event("startup")
def startup_event():
    thread = threading.Thread(target=_start_bot, daemon=True)
    thread.start()


@app.get("/")
async def root():
    return {"status": "ok"}
