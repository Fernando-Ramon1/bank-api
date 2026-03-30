from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.auth import get_current_user

router = APIRouter(tags=["money"])


@router.post("/deposit", response_model=schemas.AccountResponse)
def deposit_money(
    deposit: schemas.DepositRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    account = db.query(models.Account).filter(
        models.Account.id == deposit.account_id,
        models.Account.user_id == current_user.id
    ).first()

    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")

    if deposit.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")

    account.balance += deposit.amount

    transaction = models.Transaction(
        account_id=account.id,
        type="deposit",
        amount=deposit.amount
    )

    db.add(transaction)
    db.commit()
    db.refresh(account)

    return account


@router.post("/withdraw", response_model=schemas.AccountResponse)
def withdraw_money(
    withdraw: schemas.WithdrawRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    account = db.query(models.Account).filter(
        models.Account.id == withdraw.account_id,
        models.Account.user_id == current_user.id
    ).first()

    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")

    if withdraw.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")

    if account.balance < withdraw.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    account.balance -= withdraw.amount

    transaction = models.Transaction(
        account_id=account.id,
        type="withdraw",
        amount=withdraw.amount
    )

    db.add(transaction)
    db.commit()
    db.refresh(account)

    return account


@router.post("/transfer")
def transfer_money(
    transfer: schemas.TransferRequest,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    from_account = db.query(models.Account).filter(
        models.Account.id == transfer.from_account,
        models.Account.user_id == current_user.id
    ).first()

    to_account = db.query(models.Account).filter(
        models.Account.id == transfer.to_account,
        models.Account.user_id == current_user.id
    ).first()

    if from_account is None or to_account is None:
        raise HTTPException(status_code=404, detail="Account not found")

    if transfer.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")

    if transfer.from_account == transfer.to_account:
        raise HTTPException(status_code=400, detail="Cannot transfer to the same account")

    if from_account.balance < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    from_account.balance -= transfer.amount
    to_account.balance += transfer.amount

    transaction_out = models.Transaction(
        account_id=from_account.id,
        type="transfer out",
        amount=transfer.amount
    )

    transaction_in = models.Transaction(
        account_id=to_account.id,
        type="transfer in",
        amount=transfer.amount
    )

    db.add(transaction_out)
    db.add(transaction_in)

    db.commit()
    db.refresh(from_account)
    db.refresh(to_account)

    return {
        "message": "Transfer successful",
        "from_account": {
            "id": from_account.id,
            "owner": from_account.owner,
            "balance": from_account.balance,
            "user_id": from_account.user_id
        },
        "to_account": {
            "id": to_account.id,
            "owner": to_account.owner,
            "balance": to_account.balance,
            "user_id": to_account.user_id
        }
    }


@router.get("/transactions/{account_id}", response_model=list[schemas.TransactionResponse])
def get_transactions(
    account_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    account = db.query(models.Account).filter(
        models.Account.id == account_id,
        models.Account.user_id == current_user.id
    ).first()

    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")

    transactions = db.query(models.Transaction).filter(
        models.Transaction.account_id == account_id
    ).all()

    return transactions