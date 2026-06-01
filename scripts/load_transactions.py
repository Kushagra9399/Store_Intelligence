import pandas as pd

from app.database import SessionLocal
from app.transaction_table import TransactionTable


CSV_FILE = "data/transactions.csv"


def load_transactions():

    df = pd.read_csv(CSV_FILE)

    db = SessionLocal()

    inserted = 0

    for _, row in df.iterrows():

        invoice = str(
            row["invoice_number"]
        )

        txn = TransactionTable(
            invoice_number=invoice,
            store_id=str(row["store_id"]),
            customer_number=str(
                row["customer_number"]
            ),
            customer_name=str(
                row["customer_name"]
            ),
            order_date=str(
                row["order_date"]
            ),
            order_time=str(
                row["order_time"]
            ),
            gmv=float(row["GMV"]),
            nmv=float(row["NMV"]),
            qty=float(row["qty"]),
            product_name=str(
                row["product_name"]
            ),
            brand_name=str(
                row["brand_name"]
            )
        )

        exists = (
            db.query(TransactionTable)
            .filter(
                TransactionTable.invoice_number == row["invoice_number"],
                TransactionTable.product_name == row["product_name"]
            )
            .first()
        )

        if exists:
            continue

        db.add(txn)

        inserted += 1

    db.commit()

    db.close()

    print(
        f"Inserted {inserted} transactions"
    )


if __name__ == "__main__":

    load_transactions()