from sqlalchemy import Column, Integer, String
from app.database import Base


class Customer(Base):

    __tablename__ = "customers"

    customerNumber = Column(Integer, primary_key=True, index=True)

    customerName = Column(String)

    contactLastName = Column(String)

    contactFirstName = Column(String)

    phone = Column(String)

    addressLine1 = Column(String)

    city = Column(String)

    country = Column(String)


class Order(Base):

    __tablename__ = "orders"

    orderNumber = Column(Integer, primary_key=True)


class Product(Base):

    __tablename__ = "products"

    productCode = Column(String, primary_key=True)


class Employee(Base):

    __tablename__ = "employees"

    employeeNumber = Column(Integer, primary_key=True)


class Office(Base):

    __tablename__ = "offices"

    officeCode = Column(String, primary_key=True)


class Payment(Base):

    __tablename__ = "payments"

    customerNumber = Column(Integer, primary_key=True)


class OrderDetail(Base):

    __tablename__ = "orderdetails"

    orderNumber = Column(Integer, primary_key=True)


class ProductLine(Base):

    __tablename__ = "productlines"

    productLine = Column(String, primary_key=True)