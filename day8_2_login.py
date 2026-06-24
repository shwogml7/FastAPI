from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # React 개발 서버만 허용(허용할 출처)
    allow_credentials=True,  #(인증정보 허용, 쿠키, jWT토큰 등등)
    allow_methods=["*"],     #허용할 HTTP메서드(get, post, patch, put, delete)
    allow_headers=["*"],     #허용할 http헤더(Content-Type, Authorization)
)

class Login(BaseModel):
    userid:str
    pwd:str

@app.post('/login/{userid}/{pwd}')
async def login(login: Login):
    if login.userid != 'user':
        return{'message': '사용자 ID가 틀렸습니다.'}
    if login.pwd != '1234':
        return{'message':'비밀번호가 틀렸습니다.'}
    return{'message':'로그인 성공'}

