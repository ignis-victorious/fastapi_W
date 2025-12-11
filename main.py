#
# Import LIBRARIES
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

# Import FILES
#
# ____________________


app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get("/items/")
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):
    return {"token": token}


app = FastAPI()


@app.get(path="/")
def main() -> dict[str, str]:
    return {"message": "Hello World"}
