from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/customers/')
async def get_customers(db: Session = Depends(get_db)):
    try:
        return await service.get_customers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/id')
async def get_customers_id(query: schemas.GetCustomersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_customers_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customers/')
async def post_customers(query: schemas.PostCustomersQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.post_customers(db, query.id, query.name, query.contact_information, query.other_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customers/id/')
async def put_customers_id(query: schemas.PutCustomersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.put_customers_id(db, query.id, query.name, query.contact_information, query.other_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customers/id')
async def delete_customers_id(query: schemas.DeleteCustomersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_customers_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/')
async def get_interactions(db: Session = Depends(get_db)):
    try:
        return await service.get_interactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/interactions/id')
async def get_interactions_id(query: schemas.GetInteractionsIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_interactions_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/interactions/')
async def post_interactions(query: schemas.PostInteractionsQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.post_interactions(db, query.id, query.customer_id, query.date, query.time, query.summary)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/interactions/id/')
async def put_interactions_id(query: schemas.PutInteractionsIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.put_interactions_id(db, query.id, query.customer_id, query.date, query.time, query.summary)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/interactions/id')
async def delete_interactions_id(query: schemas.DeleteInteractionsIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_interactions_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tasks/')
async def get_tasks(db: Session = Depends(get_db)):
    try:
        return await service.get_tasks(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tasks/id')
async def get_tasks_id(query: schemas.GetTasksIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_tasks_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tasks/')
async def post_tasks(query: schemas.PostTasksQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.post_tasks(db, query.id, query.customer_id, query.employee_id, query.description, query.due_date)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tasks/id/')
async def put_tasks_id(query: schemas.PutTasksIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.put_tasks_id(db, query.id, query.customer_id, query.employee_id, query.description, query.due_date)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tasks/id')
async def delete_tasks_id(query: schemas.DeleteTasksIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_tasks_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/')
async def get_employees(db: Session = Depends(get_db)):
    try:
        return await service.get_employees(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/employees/id')
async def get_employees_id(query: schemas.GetEmployeesIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_employees_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/employees/')
async def post_employees(query: schemas.PostEmployeesQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.post_employees(db, query.id, query.name, query.job_title, query.contact_details)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/employees/id/')
async def put_employees_id(query: schemas.PutEmployeesIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.put_employees_id(db, query.id, query.name, query.job_title, query.contact_details)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/employees/id')
async def delete_employees_id(query: schemas.DeleteEmployeesIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_employees_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

