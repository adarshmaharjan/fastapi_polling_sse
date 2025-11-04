from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
import asyncio
from fastapi.responses import StreamingResponse, HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


async def sse_generator():
    counter = 1
    while True:
        yield f"data: Event {counter}\n\n"
        counter += 1
        await asyncio.sleep(2)


@app.get("/sse")
async def sse_endpoint():
    return StreamingResponse(sse_generator(), media_type="text/event-stream")


@app.get("/items/{id}", response_class=HTMLResponse)
async def read_root(request: Request, id: str):
    # return {"message": "Welcome to SSE example with Fast API"}
    return templates.TemplateResponse(
        request=request, name="index.html", context={"id": id}
    )
