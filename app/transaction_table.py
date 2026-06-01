from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database import Base


class TransactionTable(Base):

    __tablename__ = "transactions"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    invoice_number = Column(String)

    store_id = Column(String)

    customer_number = Column(String)

    customer_name = Column(String)

    order_date = Column(String)

    order_time = Column(String)

    gmv = Column(Float)

    nmv = Column(Float)

    qty = Column(Float)

    product_name = Column(String)

    brand_name = Column(String)