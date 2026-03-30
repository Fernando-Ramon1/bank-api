from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class AccountCreate(BaseModel):
    owner: str


class AccountResponse(BaseModel):
    id: int
    owner: str
    balance: float
    user_id: int

    class Config:
        from_attributes = True


class DepositRequest(BaseModel):
    account_id: int
    amount: float


class WithdrawRequest(BaseModel):
    account_id: int
    amount: float


class TransferRequest(BaseModel):
    from_account: int
    to_account: int
    amount: float


class TransactionResponse(BaseModel):
    id: int
    account_id: int
    type: str
    amount: float

    class Config:
        from_attributes = True