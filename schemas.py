from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    id: Any
    name: str
    contact_information: str
    other_data: str


class ReadCustomers(BaseModel):
    id: Any
    name: str
    contact_information: str
    other_data: str
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    id: Any
    customer_id: int
    date: datetime.date
    time: Any
    summary: str


class ReadInteractions(BaseModel):
    id: Any
    customer_id: int
    date: datetime.date
    time: Any
    summary: str
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    id: Any
    customer_id: int
    employee_id: int
    description: str
    due_date: datetime.date


class ReadTasks(BaseModel):
    id: Any
    customer_id: int
    employee_id: int
    description: str
    due_date: datetime.date
    class Config:
        from_attributes = True


class Employees(BaseModel):
    id: Any
    name: str
    job_title: str
    contact_details: str


class ReadEmployees(BaseModel):
    id: Any
    name: str
    job_title: str
    contact_details: str
    class Config:
        from_attributes = True




# Query Parameter Validation Schemas

class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostCustomersQueryParams(BaseModel):
    """Query parameter validation for post_customers"""
    id: int = Field(..., ge=1, description="Id")
    name: Optional[str] = Field(None)
    contact_information: Optional[str] = Field(None)
    other_data: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class PutCustomersIdQueryParams(BaseModel):
    """Query parameter validation for put_customers_id"""
    id: int = Field(..., ge=1, description="Id")
    name: Optional[str] = Field(None)
    contact_information: Optional[str] = Field(None)
    other_data: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for get_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostInteractionsQueryParams(BaseModel):
    """Query parameter validation for post_interactions"""
    id: int = Field(..., ge=1, description="Id")
    customer_id: Optional[int] = Field(None)
    date: Optional[datetime.date] = Field(None)
    time: Optional[str] = Field(None)
    summary: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class PutInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for put_interactions_id"""
    id: int = Field(..., ge=1, description="Id")
    customer_id: Optional[int] = Field(None)
    date: Optional[datetime.date] = Field(None)
    time: Optional[str] = Field(None)
    summary: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class DeleteInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostTasksQueryParams(BaseModel):
    """Query parameter validation for post_tasks"""
    id: int = Field(..., ge=1, description="Id")
    customer_id: Optional[int] = Field(None)
    employee_id: Optional[int] = Field(None)
    description: Optional[str] = Field(None)
    due_date: Optional[datetime.date] = Field(None)

    class Config:
        populate_by_name = True


class PutTasksIdQueryParams(BaseModel):
    """Query parameter validation for put_tasks_id"""
    id: int = Field(..., ge=1, description="Id")
    customer_id: Optional[int] = Field(None)
    employee_id: Optional[int] = Field(None)
    description: Optional[str] = Field(None)
    due_date: Optional[datetime.date] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostEmployeesQueryParams(BaseModel):
    """Query parameter validation for post_employees"""
    id: int = Field(..., ge=1, description="Id")
    name: Optional[str] = Field(None)
    job_title: Optional[str] = Field(None)
    contact_details: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class PutEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for put_employees_id"""
    id: int = Field(..., ge=1, description="Id")
    name: Optional[str] = Field(None)
    job_title: Optional[str] = Field(None)
    contact_details: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
