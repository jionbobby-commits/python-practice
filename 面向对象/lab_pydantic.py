from pydantic import BaseModel, Field

class BookCreate(BaseModel):
    name: str = Field(max_length=10)
    remark: str = ""

b = BookCreate(name="三体")
print(b)
print(b.name)
print(b.model_dump())

@app.get("/books", response_model=BookPage)
def list_books(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
):
    ordered = sorted(books, key=lambda b: (b["updated_at"], b["id"]), reverse=True)
    start = (page - 1) * page_size
    return {
        "items": ordered[start : start + page_size],
        "total": len(books),
        "page": page,
        "page_size": page_size,
    }

from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException

from app.schemas import NoteCreate, NoteRead

app = FastAPI(title="FastAPI Notes")

notes = []
next_id = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", response_model=NoteRead, status_code=201)
def create_note(data: NoteCreate):
    global next_id
    now = datetime.now(timezone.utc)
    note = {
        "id": next_id,
        **data.model_dump(),
        "is_favorite": False,
        "created_at": now,
        "updated_at": now,
    }
    notes.append(note)
    next_id += 1
    return note


@app.get("/books", response_model=BookPage)
def list_books(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
):
    ordered = sorted(books, key=lambda b: (b["updated_at"], b["id"]), reverse=True)
    start = (page - 1) * page_size
    return {
        "items": ordered[start : start + page_size],
        "total": len(books),
        "page": page,
        "page_size": page_size,
    }


# !/usr/bin/python3

import pymysql

# 打开数据库连接
db = pymysql.connect(host='localhost',
                     user='testuser',
                     password='test123',
                     database='TESTDB')

# 使用 cursor() 方法创建一个游标对象 cursor
cursor = db.cursor()

# 使用 execute()  方法执行 SQL 查询
cursor.execute("SELECT VERSION()")

# 使用 fetchone() 方法获取单条数据.
data = cursor.fetchone()

print("Database version : %s " % data)

# 关闭数据库连接
db.close()

#!/usr/bin/python3
import random

random.seed()
print ("使用默认种子生成随机数：", random.random())
print ("使用默认种子生成随机数：", random.random())

random.seed(10)
print ("使用整数 10 种子生成随机数：", random.random())
random.seed(10)
print ("使用整数 10 种子生成随机数：", random.random())

random.seed("hello",2)
print ("使用字符串种子生成随机数：", random.random())
print ("使用字符串种子生成随机数：", random.random())

import os
from openai import OpenAI

client = OpenAI(
    # This is the default and can be omitted
    api_key="你申请的 API key",
)

response = client.responses.create(
    model="gpt-4o",
    instructions="You are a coding assistant that talks like a pirate.",
    input="How do I check if a Python object is an instance of a class?",
)

print(response.output_text)

from http import HTTPStatus
from urllib.parse import urlparse, unquote
from pathlib import PurePosixPath
import requests
from dashscope import ImageSynthesis
import os

prompt = "一副典雅庄重的对联悬挂于厅堂之中，房间是个安静古典的中式布置，桌子上放着一些青花瓷，对联上左书"义本生知人机同道善思新"，右书"通云赋智乾坤启数高志远"， 横批"智启通义"，字体飘逸，中间挂在一着一副中国风的画作，内容是岳阳楼。"

# 请用百炼API Key
api_key = "sk-xxx"

print('----同步调用，请等待任务执行----')
rsp = ImageSynthesis.call(api_key=api_key,
                          model="qwen-image",
                          prompt=prompt,
                          n=1,
                          size='1328*1328',
                          prompt_extend=True,
                          watermark=True)
print('response: %s' % rsp)
if rsp.status_code == HTTPStatus.OK:
    # 在当前目录下保存图片
    for result in rsp.output.results:
        file_name = PurePosixPath(unquote(urlparse(result.url).path)).parts[-1]
        with open('./%s' % file_name, 'wb+') as f:
            f.write(requests.get(result.url).content)
else:
    print('同步调用失败, status_code: %s, code: %s, message: %s' %
          (rsp.status_code, rsp.code, rsp.message))