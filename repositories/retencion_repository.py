from database.connection import get_connection
from models.retencion import Retencion

class RetencionRepository:
    def _row_to_retencion(self, row) -> Retencion:
        """Convert a sqlite3.Row into a Retencion dataclass."""
        return Retencion(
            retencion_id=row["retencion_id"],
            factura_id=row["factura_id"],
            impuesto=row["impuesto"],
            codigo_retencion=row["codigo_retencion"],
            porcentaje=row["porcentaje"],
            base_imponible=row["base_imponible"],
            valor_retenido=row["valor_retenido"],
            fecha_registro=row["fecha_registro"]
        )

    def insert(self, record: Retencion) -> int:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT into retenciones (
                factura_id,
                impuesto,
                codigo_retencion,
                porcentaje,
                base_imponible,
                valor_retenido
            )
            VALUES (?, ?, ?, ?, ?, ?);
            """

            values = (
                record.factura_id,
                record.impuesto,
                record.codigo_retencion,
                record.porcentaje,
                record.base_imponible,
                record.valor_retenido,
            )

            cursor.execute(query, values)
            connection.commit()

            # Update the dataclass with the auto-generated ID
            record.retencion_id = cursor.lastrowid
            
            return cursor.lastrowid
    

    def insert_many(self, records: list[Retencion]) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO retenciones (
                factura_id,
                impuesto,
                codigo_retencion,
                porcentaje,
                base_imponible,
                valor_retenido
            )
            VALUES (?, ?, ?, ?, ?, ?);
            """

            # Create a list of tuples to pass to the executemany() method
            values_list = [
                (
                    record.factura_id,
                    record.impuesto,
                    record.codigo_retencion,
                    record.porcentaje,
                    record.base_imponible,
                    record.valor_retenido,
                )
                for record in records
            ]

            # Run the same SQL statement with multiple sets of parameters in one call
            cursor.executemany(query, values_list)
            connection.commit()


    def get_by_id(self, record_id: int) -> Retencion | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                retencion_id,
                factura_id,
                impuesto,
                codigo_retencion,
                porcentaje,
                base_imponible,
                valor_retenido,
                fecha_registro
            FROM retenciones
            WHERE retencion_id = ?;
            """

            cursor.execute(query, (record_id,))
            row = cursor.fetchone()
            return self._row_to_retencion(row) if row else None

    def get_all(self) -> list[Retencion]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                retencion_id,
                factura_id,
                impuesto,
                codigo_retencion,
                porcentaje,
                base_imponible,
                valor_retenido,
                fecha_registro
            FROM retenciones;
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            
            return [self._row_to_retencion(row) for row in rows]
    
    def update(self, record: Retencion) -> None:
        # If a "retencion" instance hasn't been added to the database yet, raise:
        if record.retencion_id is None:
            raise ValueError("Cannot update the record: the object is not present in the database yet.")

        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            UPDATE retenciones
            SET
                factura_id = ?,
                impuesto = ?,
                codigo_retencion = ?,
                porcentaje = ?,
                base_imponible = ?,
                valor_retenido = ?
            WHERE retencion_id = ?;
            """

            values = (
                record.factura_id,
                record.impuesto,
                record.codigo_retencion,
                record.porcentaje,
                record.base_imponible,
                record.valor_retenido,
                record.retencion_id  # This value allows the update
            )

            cursor.execute(query, values)
            connection.commit()

    def list_by_invoice(self, invoice_id: int) -> list[Retencion]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                retencion_id,
                factura_id,
                impuesto,
                codigo_retencion,
                porcentaje,
                base_imponible,
                valor_retenido,
                fecha_registro
            FROM retenciones
            WHERE factura_id = ?;
            """

            cursor.execute(query, (invoice_id,))
            rows = cursor.fetchall()
            
            return [self._row_to_retencion(row) for row in rows]

    def delete_by_id(self, record_id: int) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            DELETE FROM retenciones
            WHERE retencion_id = ?;
            """

            cursor.execute(query, (record_id,))
            connection.commit()

    def delete_by_invoice_id(self, record_id: int) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            DELETE FROM retenciones
            WHERE factura_id = ?;
            """

            cursor.execute(query, (record_id,))
            connection.commit()

    def exists_by_invoice_id(self, invoice_id: int) -> bool:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 1
            FROM retenciones
            WHERE factura_id = ?;
            """

            cursor.execute(query, (invoice_id,))
            
            return cursor.fetchone() is not None
    
    def get_total_retained(self, tax: str) -> float:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                COALESCE(SUM(valor_retenido), 0)
            FROM retenciones
            WHERE impuesto = ?;
            """

            cursor.execute(query, (tax.upper(),))
            row = cursor.fetchone()
            
            return float(row[0]) if row else 0.0

