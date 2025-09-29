from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from .api import routes
from .core.config import settings

app = FastAPI(title='Currency Converter')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['GET','POST','OPTIONS'],
    allow_headers=['*'],
)

app.mount('/static', StaticFiles(directory='app/static'), name='static')
templates = Jinja2Templates(directory='app/templates')

app.include_router(routes.router, prefix='/api')

@app.get('/', response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse('index.html', {'request': request, 'title': 'Currency Converter'})

@app.get('/health')
def health():
    return {'status': 'ok'}
