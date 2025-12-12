#
# Import LIBRARIES
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer

# Import FILES
from .models.models import User
#
# ____________________


app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get(path="/")
def main() -> dict[str, str]:
    return {"message": "Hello World"}


@app.get(path="/items/")
async def read_items(token: Annotated[str, Depends(dependency=oauth2_scheme)]) -> dict[str, str]:
    return {"token": token}



#
# Import LIBRARIES
# Import FILES
#
# ____________________
