# app/pos_importer.py

import pandas as pd

from sqlalchemy.orm import Session

from app.models import (
    TransactionRecord
)


class POSImporter:

    @staticmethod
    def import_csv(
        db: Session,
        csv_path: str
    ):

        df = pd.read_csv(
            csv_path
        )

        inserted = 0

        for _, row in df.iterrows():

            existing = (
                db.query(TransactionRecord)
                .filter(
                    TransactionRecord.transaction_id
                    == row["transaction_id"]
                )
                .first()
            )

            if existing:
                continue

            txn = TransactionRecord(
                transaction_id=row[
                    "transaction_id"
                ],
                store_id=row[
                    "store_id"
                ],
                timestamp=pd.to_datetime(
                    row["timestamp"]
                ),
                basket_value=float(
                    row["basket_value_inr"]
                )
            )

            db.add(txn)

            inserted += 1

        db.commit()

        return inserted