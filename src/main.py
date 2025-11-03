from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import uuid4 as uuid
from typing import Optional, Text
from datetime import datetime
import requests


app = FastAPI()

@app.get("/data_externa/")

async def get_data_externa():
    try:
        resp = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=10)
        resp.raise_for_status()
        
    except requests.RequestException as e:
        raise HTTPException(status_code=503, detail="Error al obtener datos externos") from e
    
    return resp.json()

posts = []

class Post(BaseModel):
    
    id: Optional[str] = None
    title: str
    author: str
    content: Text
    created_at: datetime = datetime.now()
    published_at: Optional[datetime]
    published: bool = False

@app.get("/")

async def read_root():
    return {"Proyecto": "ICS"}

#Crea un libro (persiste en MongoDB).
@app.post("/Posts")

async def create_post(post: Post):
    post.id = str(uuid())
    posts.append(post.dict())
    return {"message": "Post creado", "post": post}

#Lee todos los libros de la DB
@app.get("/get")

async def get_posts(): 
    
    return {"posts": posts}

#Consulta un libro por id
@app.get("/get/{book_id}")

async def get_book(book_id: str):
    
    # Lógica para leer un libro por ID de MongoDB
    #return {"book": {"id": book_id}}
    for post in posts:
        if post["id"] == book_id:
            return {"post": post}
    raise HTTPException(status_code=404, detail="Post not found")

#actualiza el libros pro id
@app.put("/put/{book_id}")

async def update_book(book_id: str, book: dict):
    
    for index, post in enumerate(posts):
        if  post["id"] == book_id:
            posts[index].update(book)
            posts[index]["id"] = book_id
            return {"message": "Post actualizado", "post": posts[index]}
    # Lógica para actualizar un libro por ID de MongoDB
    # Asignar el ID proporcionado al libro y devolverlo
        book["id"] = book_id
        return {"message": "Libro actualizado", "book": book}
    raise HTTPException(status_code=404, detail="Post not found")

#Elimina un libro por id
@app.delete("/delete/{book_id}")

async def delete_book(book_id: str):
    
    for post in enumerate(posts): 
        
        if post[1]["id"] == book_id:
            posts.pop(post[0])
            return {"message": "Post eliminado", "book_id": book_id}
        
    raise HTTPException(status_code=404, detail="Post not found")