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

# create an instance of the OAuth2PasswordBearer class and pass in the tokenUrl parameter that contains the URL that the client (the frontend running in the user's browser) will use to send the username and password in order to get a token
#  This parameter doesn't create an endpoint(path operation), but declares that the URL '/token' will be the one that the client should use to get the token.
# The oauth2_scheme variable is an instance of OAuth2PasswordBearer and also a "callable": oauth2_scheme(some, parameters)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.get(path="/")
def main() -> dict[str, str]:
    return {"message": "Hello World"}


# @app.get(path="/items/")
# async def read_items(token: Annotated[str, Depends(dependency=oauth2_scheme)]) -> dict[str, str]:
#     return {"token": token}


def fake_decode_token(token):
    return User(
        username=token + "fakedecoded", email="john@example.com", full_name="John Doe"
    )


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    user = fake_decode_token(token)
    return user


@app.get("/users/me")
async def read_users_me(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user


#
# Import LIBRARIES
# Import FILES
#
# ____________________
