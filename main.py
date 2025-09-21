from fastapi import FastAPI, Request
from datetime import datetime
from hypercorn.config import Config
from hypercorn.asyncio import serve
from asyncio import run

app: FastAPI = FastAPI()
config: Config = Config()
config.bind = ['0.0.0.0:8000']


@app.get('/{cookie}')
def log_cookie(cookie: str, request: Request):
    with open('cookies.log', 'a') as log:
        time: str = datetime.now().strftime('%m/%d/%Y %H:%M:%S')
        referer: str | None = request.headers.get('Referer')
        msg: str = f'[{time}] Cookie: {cookie}, Referer: {referer}'
        log.write(f'{msg}\n')
        print(msg)
    return { 'status': 200 }


run(serve(app, config))
