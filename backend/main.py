from fastapi import FastAPI
from pydantic import BaseModel
from jose import jwt
from datetime import datetime, timedelta


app = FastAPI()

userTable = {}

SECRET_KEY = 'mohankrishna'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def createAccessToken(data):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    
    return  jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM )

class userCredentials(BaseModel):
    username : str
    password : str

class usersignup(userCredentials):
    phoneNumber : int


@app.get("/")
def test():
    return {"message": "hello world"}




@app.post("/signin")
def signin(user : userCredentials):
    username = user.username
    password = user.password
    
    value = userTable.get(username)
    print("value",value)
    
    if value is None:
        return {"message":"username does not exist"}
    
    
    if password != value["password"]:
        return {"message":"password is incorrect"}
    
    token = createAccessToken({'username': username})
    return {"token":token}

@app.post("/signUp")
def signUp(user:usersignup):
    username = user.username
    password = user.password
    phoneNumber = user.phoneNumber
    
    userTable[username] = {"password" : password, "phoneNumber": phoneNumber}
    
    return {"message": "signed up successfully"}

    



    
    
    
    
    
   
        
    