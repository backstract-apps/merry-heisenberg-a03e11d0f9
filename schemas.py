from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[float]=None
    purpose: Optional[str]=None
    term_months: Optional[int]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[float]=None
    purpose: Optional[str]=None
    term_months: Optional[int]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    user_id: Optional[int]=None
    loan_amount: Optional[Any]=None
    purpose: Optional[str]=None
    term_months: Optional[int]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoanApplicationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    loan_amount: Optional[Any]=None
    purpose: Optional[str]=None
    term_months: Optional[int]=None
    employment_status: Optional[str]=None
    monthly_income: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True

