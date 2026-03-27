from fastapi import FastAPI, Depends, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
import uvicorn
from fastapi.staticfiles import StaticFiles
from schemas import (CategoryCreate, CategoryResponse,
                     NewsCreate, NewsResponse)
from database import get_db, engine, Base, MEDIA_DIR
import crud

app = FastAPI()

app.mount(f'/{MEDIA_DIR}', StaticFiles(directory='media'), name='media')

async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup_event():
    await init_db()

@app.post('/category/', response_model=CategoryResponse)
async def create_category_endpoint(category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category, db)

@app.get('/category/', response_model=list[CategoryResponse])
async def read_category_endpoint(db: AsyncSession = Depends(get_db)):
    return await crud.create_category(db)

@app.get('/category/{category_id}/', response_model=CategoryResponse)
async def read_category_endpoint(category_id: int,  db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category_id, db)

@app.put('/category/{category_id}/', response_model=CategoryResponse)
async def update_category_endpoint(category_id:int, category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category_id, category, db)

@app.post('/category/', response_model=CategoryResponse)
async def create_category_endpoint(category: CategoryCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category, db)

@app.delete('/category/{category_id}/', response_model=CategoryResponse)
async def read_category_endpoint(category_id: int,  db: AsyncSession = Depends(get_db)):
    return await crud.create_category(category_id, db)

@app.post('/news/', response_model=NewsResponse)
async def create_news_endpoint(title: str,
                               category_id = int,
                               image: UploadFile = None,
                               video: UploadFile = None,
                               db: AsyncSession = Depends(get_db)):
    news = NewsCreate(title=title, category_id=category_id)
    return await crud.create_news(news, db, image, video)


@app.get('/news/', response_model=list[NewsResponse])
async def read_news_endpoint(db: AsyncSession = Depends(get_db)):
    return await crud.read_news(db)


@app.get('/news/{news_id}/', response_model=NewsResponse)
async def read_one_news_endpoint(news_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.read_one_news(news_id, db)


@app.put('/news/{news_id}/', response_model=NewsResponse)
async def update_news_endpoint(news_id: int, news: NewsCreate, db: AsyncSession = Depends(get_db)):
    return await crud.update_news(news_id, news, db)


@app.delete('/news/{news_id}/', response_model=NewsResponse)
async def delete_news_endpoint(news_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_news(news_id, db)

if __name__ == '__main__':
    uvicorn.run(app)