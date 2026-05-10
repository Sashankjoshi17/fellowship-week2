from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import asyncio
import time
from app.database import get_db
from app import crud, schemas
from app.logger import logger

router = APIRouter()


@router.get("/customers", response_model=list[schemas.CustomerOut])
def read_customers(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    logger.info("GET /customers")

    return crud.get_customers(db, skip=skip, limit=limit)


@router.get("/customers/{customer_id}",
            response_model=schemas.CustomerOut)
def read_customer(customer_id: int,
                  db: Session = Depends(get_db)):

    customer = crud.get_customer(db, customer_id)

    if customer is None:

        logger.error(f"Customer not found ID={customer_id}")

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.post("/customers",
             response_model=schemas.CustomerOut)
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):

    return crud.create_customer(db, customer)


@router.put("/customers/{customer_id}",
            response_model=schemas.CustomerOut)
def update_customer(
    customer_id: int,
    customer: schemas.CustomerUpdate,
    db: Session = Depends(get_db)
):

    updated = crud.update_customer(db, customer_id, customer)

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return updated


@router.delete("/customers/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    deleted = crud.delete_customer(db, customer_id)

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return {"message": "Customer deleted successfully"}


@router.get("/customers/count")
async def customers_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /customers/count")

    count = await crud.count_customers(db)

    return {"customers": count}


@router.get("/orders/count")
async def orders_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /orders/count")

    count = await crud.count_orders(db)

    return {"orders": count}


@router.get("/products/count")
async def products_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /products/count")

    count = await crud.count_products(db)

    return {"products": count}


@router.get("/employees/count")
async def employees_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /employees/count")

    count = await crud.count_employees(db)

    return {"employees": count}


@router.get("/offices/count")
async def offices_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /offices/count")

    count = await crud.count_offices(db)

    return {"offices": count}


@router.get("/payments/count")
async def payments_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /payments/count")

    count = await crud.count_payments(db)

    return {"payments": count}


@router.get("/orderdetails/count")
async def orderdetails_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /orderdetails/count")

    count = await crud.count_orderdetails(db)

    return {"orderdetails": count}


@router.get("/productlines/count")
async def productlines_count(
    db: Session = Depends(get_db)
):

    logger.info("GET /productlines/count")

    count = await crud.count_productlines(db)

    return {"productlines": count}



@router.get("/overall_counts")
async def overall_counts(
    db: Session = Depends(get_db)
):

    logger.info("GET /overall_counts")

    start_time = time.time()

    logger.info("Starting concurrent tasks")

    results = await asyncio.gather(

        crud.count_customers(db),

        crud.count_orders(db),

        crud.count_products(db),

        crud.count_employees(db),

        crud.count_offices(db),

        crud.count_payments(db),

        crud.count_orderdetails(db),

        crud.count_productlines(db)

    )

    logger.info("All concurrent tasks completed")

    response_time = time.time() - start_time

    logger.info(
        f"/overall_counts completed in {response_time:.4f} seconds"
    )

    return {

        "customers": results[0],

        "orders": results[1],

        "products": results[2],

        "employees": results[3],

        "offices": results[4],

        "payments": results[5],

        "orderdetails": results[6],

        "productlines": results[7]
    }