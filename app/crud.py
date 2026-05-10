from sqlalchemy.orm import Session
from app import models, schemas
from app.logger import logger
from sqlalchemy import func
from app import models

def get_customers(db: Session, skip: int = 0, limit: int = 10):

    logger.info(f"Fetching customers skip={skip} limit={limit}")

    return db.query(models.Customer).offset(skip).limit(limit).all()


def get_customer(db: Session, customer_id: int):

    logger.info(f"Fetching customer ID {customer_id}")

    customer = db.query(models.Customer).filter(
        models.Customer.customerNumber == customer_id
    ).first()

    if not customer:
        logger.warning(f"Customer not found ID={customer_id}")

    return customer


def create_customer(db: Session, customer: schemas.CustomerCreate):

    logger.info("Creating customer")

    db_customer = models.Customer(**customer.dict())

    db.add(db_customer)

    db.commit()

    db.refresh(db_customer)

    return db_customer


def update_customer(
    db: Session,
    customer_id: int,
    customer: schemas.CustomerUpdate
):

    db_customer = get_customer(db, customer_id)

    if not db_customer:
        return None

    update_data = customer.dict(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_customer, key, value)

    db.commit()

    db.refresh(db_customer)

    logger.info(f"Updated customer ID={customer_id}")

    return db_customer


def delete_customer(db: Session, customer_id: int):

    db_customer = get_customer(db, customer_id)

    if not db_customer:
        return None

    db.delete(db_customer)

    db.commit()

    logger.info(f"Deleted customer ID={customer_id}")

    return db_customer

async def count_customers(db):

    logger.info("Counting customers")

    return db.query(func.count(
        models.Customer.customerNumber
    )).scalar() or 0


async def count_orders(db):

    logger.info("Counting orders")

    return db.query(func.count(
        models.Order.orderNumber
    )).scalar() or 0


async def count_products(db):

    logger.info("Counting products")

    return db.query(func.count(
        models.Product.productCode
    )).scalar() or 0


async def count_employees(db):

    logger.info("Counting employees")

    return db.query(func.count(
        models.Employee.employeeNumber
    )).scalar() or 0


async def count_offices(db):

    logger.info("Counting offices")

    return db.query(func.count(
        models.Office.officeCode
    )).scalar() or 0


async def count_payments(db):

    logger.info("Counting payments")

    return db.query(func.count(
        models.Payment.customerNumber
    )).scalar() or 0


async def count_orderdetails(db):

    logger.info("Counting orderdetails")

    return db.query(func.count(
        models.OrderDetail.orderNumber
    )).scalar() or 0


async def count_productlines(db):

    logger.info("Counting productlines")

    return db.query(func.count(
        models.ProductLine.productLine
    )).scalar() or 0