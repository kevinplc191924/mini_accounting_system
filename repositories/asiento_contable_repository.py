from database.connection import get_connection
from models.asiento_contable import AsientoContable
from datetime import date, datetime

class AsientoContableRepository:
    def _row_to_asiento(self, row) -> AsientoContable:
        """Convert a sqlite3.Row into an AsientoContable dataclass."""
        return AsientoContable(
            asiento_id=row["asiento_id"],
            fecha=row["fecha"],
            descripcion=row["descripcion"],
            cuenta_id=row["cuenta_id"],
            debe=row["debe"],
            haber=row["haber"],
            factura_id=row["factura_id"],
            retencion_id=row["retencion_id"],
            fecha_registro=row["fecha_registro"]
        )

    def insert(self, record: AsientoContable) -> int:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO asientos_contables (
                fecha,
                descripcion,
                cuenta_id,
                debe,
                haber,
                factura_id,
                retencion_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?);
            """

            values = (
                record.fecha,
                record.descripcion,
                record.cuenta_id,
                record.debe,
                record.haber,
                record.factura_id,
                record.retencion_id
            )

            cursor.execute(query, values)
            connection.commit()

            # Update the dataclass with the auto-generated ID
            record.asiento_id = cursor.lastrowid
            
            return cursor.lastrowid

    def insert_many(self, records: list[AsientoContable]) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO asientos_contables (
                fecha,
                descripcion,
                cuenta_id,
                debe,
                haber,
                factura_id,
                retencion_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?);
            """

            values_list = [
                (
                    record.fecha,
                    record.descripcion,
                    record.cuenta_id,
                    record.debe,
                    record.haber,
                    record.factura_id,
                    record.retencion_id
                )
                for record in records
            ]

            cursor.executemany(query, values_list)
            connection.commit()

    def get_by_id(self, record_id: int) -> AsientoContable | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                asiento_id,
                fecha,
                descripcion,
                cuenta_id,
                debe,
                haber,
                factura_id,
                retencion_id,
                fecha_registro
            FROM asientos_contables
            WHERE asiento_id = ?;
            """

            cursor.execute(query, (record_id,))
            row = cursor.fetchone()
            
            return self._row_to_asiento(row) if row else None

    def get_all(self) -> list[AsientoContable]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                asiento_id,
                fecha,
                descripcion,
                cuenta_id,
                debe,
                haber,
                factura_id,
                retencion_id,
                fecha_registro
            FROM asientos_contables;
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            
            return [self._row_to_asiento(row) for row in rows]

    def list_by_factura(self, factura_id: int) -> list[AsientoContable]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                asiento_id,
                fecha,
                descripcion,
                cuenta_id,
                debe,
                haber,
                factura_id,
                retencion_id,
                fecha_registro
            FROM asientos_contables
            WHERE factura_id = ?;
            """

            cursor.execute(query, (factura_id,))
            rows = cursor.fetchall()
            
            return [self._row_to_asiento(row) for row in rows]

    def list_by_retencion(self, retencion_id: int) -> list[AsientoContable]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                asiento_id,
                fecha,
                descripcion,
                cuenta_id,
                debe,
                haber,
                factura_id,
                retencion_id,
                fecha_registro
            FROM asientos_contables
            WHERE retencion_id = ?;
            """

            cursor.execute(query, (retencion_id,))
            rows = cursor.fetchall()
            
            return [self._row_to_asiento(row) for row in rows]

    def update(self, record: AsientoContable) -> None:
        # If an "asiento" instance hasn't been added to the database yet, raise:
        if record.asiento_id is None:
            raise ValueError("Cannot update the record: the object is not present in the database yet.")

        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            UPDATE asientos_contables
            SET
                fecha = ?,
                descripcion = ?,
                cuenta_id = ?,
                debe = ?,
                haber = ?,
                factura_id = ?,
                retencion_id = ?
            WHERE asiento_id = ?;
            """

            values = (
                record.fecha,
                record.descripcion,
                record.cuenta_id,
                record.debe,
                record.haber,
                record.factura_id,
                record.retencion_id,
                record.asiento_id  # This key allows the update
            )

            cursor.execute(query, values)
            connection.commit()

    def delete_by_id(self, record_id: int) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            DELETE FROM asientos_contables
            WHERE asiento_id = ?;
            """

            cursor.execute(query, (record_id,))
            connection.commit()
