
#
# Import LIBRARIES
from pydantic import BaseModel
# Import FILES
#
# ____________________




class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None

    