from database.connection import get_connection
from models.factura import Factura
from datetime import date

class FacturaRepository:
    def _row_to_factura(self, row) -> Factura:
        """Convert a sqlite3.Row into a Factura dataclass."""
        return Factura(
            factura_id=row["factura_id"],
            numero_factura=row["numero_factura"],
            clave_acceso=row["clave_acceso"],
            tercero_id=row["tercero_id"],
            fecha_emision=row["fecha_emision"],
            categoria_id=row["categoria_id"],
            subtotal_0=row["subtotal_0"],
            subtotal_15=row["subtotal_15"],
            iva=row["iva"],
            total=row["total"],
            tipo_documento=row["tipo_documento"],
            fecha_registro=row["fecha_registro"]
        )

    def insert(self, record: Factura) -> int:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO facturas (
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """

            values = (
                record.numero_factura,
                record.clave_acceso,
                record.tercero_id,
                record.fecha_emision,
                record.categoria_id,
                record.subtotal_0,
                record.subtotal_15,
                record.iva,
                record.total,
                record.tipo_documento
            )

            cursor.execute(query, values)
            connection.commit()

            # Update the dataclass with the auto-generated ID
            record.factura_id = cursor.lastrowid
            
            return cursor.lastrowid

    def get_by_id(self, record_id: int) -> Factura | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                factura_id,
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento,
                fecha_registro
            FROM facturas
            WHERE factura_id = ?;
            """

            cursor.execute(query, (record_id,))
            row = cursor.fetchone()
            
            return self._row_to_factura(row) if row else None
    
    def get_by_invoice_number(self, invoice_number: str) -> Factura | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                factura_id,
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento,
                fecha_registro
            FROM facturas
            WHERE numero_factura = ?;
            """

            cursor.execute(query, (invoice_number,))
            row = cursor.fetchone()
            
            return self._row_to_factura(row) if row else None

    def get_by_access_key(self, access_key: str) -> Factura | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                factura_id,
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento,
                fecha_registro
            FROM facturas
            WHERE clave_acceso = ?;
            """

            cursor.execute(query, (access_key,))
            row = cursor.fetchone()
            
            return self._row_to_factura(row) if row else None

    def exists_by_access_key(self, access_key: str) -> bool:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 1
            FROM facturas
            WHERE clave_acceso = ?;
            """
            
            cursor.execute(query, (access_key,))
            
            return cursor.fetchone() is not None
    
    def get_all(self) -> list[Factura]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                factura_id,
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento,
                fecha_registro
            FROM facturas;
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            
            return [self._row_to_factura(row) for row in rows]
    
    def update(self, record: Factura) -> None:
        # If a "factura" instance hasn't been added to the database yet, raise:
        if record.factura_id is None:
            raise ValueError("Cannot update the record: the object is not present in the database yet.")

        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            UPDATE facturas
            SET
                numero_factura = ?,
                clave_acceso = ?,
                tercero_id = ?,
                fecha_emision = ?,
                categoria_id = ?,
                subtotal_0 = ?,
                subtotal_15 = ?,
                iva = ?,
                total = ?,
                tipo_documento = ?
            WHERE factura_id = ?;
            """

            values = (
                record.numero_factura,
                record.clave_acceso,
                record.tercero_id,
                record.fecha_emision,
                record.categoria_id,
                record.subtotal_0,
                record.subtotal_15,
                record.iva,
                record.total,
                record.tipo_documento,
                record.factura_id  # This key allows the update
            )

            cursor.execute(query, values)
            connection.commit()
    
    def list_by_third_party(self, third_party_id: int) -> list[Factura]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                factura_id,
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento,
                fecha_registro
            FROM facturas
            WHERE tercero_id = ?;
            """

            cursor.execute(query, (third_party_id,))
            rows = cursor.fetchall()
            
            return [self._row_to_factura(row) for row in rows]
    
    # I implemented this short-logic version for the queries of sales and purchases.
    # As long as the queries match the schema and the rows are returned as dicts, they'll be fine.
    # The purpose of doing this is learning another ways to write these kind of queries I've used so far.
    def list_purchases(self) -> list[Factura]:
        with get_connection() as connection:
            cursor = connection.cursor()

            # Select all the fields
            query = """
            SELECT *
            FROM facturas
            WHERE tipo_documento = 'COMPRA';
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            
            # Unpack the result of row to fill Factura
            return [Factura(**row) for row in rows]
    
    def list_sales(self) -> list[Factura]:
        with get_connection() as connection:
            cursor = connection.cursor()

            # Select all the fields
            query = """
            SELECT *
            FROM facturas
            WHERE tipo_documento = 'VENTA';
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            return [Factura(**row) for row in rows]
    
    def search_between_dates(self, start_date: date, end_date: date) -> list[Factura]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 
                factura_id,
                numero_factura,
                clave_acceso,
                tercero_id,
                fecha_emision,
                categoria_id,
                subtotal_0,
                subtotal_15,
                iva,
                total,
                tipo_documento,
                fecha_registro
            FROM facturas
            WHERE fecha_emision BETWEEN ? AND ?;
            """

            # Convert dates to ISO strings for SQLite
            cursor.execute(query, (start_date.isoformat(), end_date.isoformat()))
            rows = cursor.fetchall()
            return [self._row_to_factura(row) for row in rows]

