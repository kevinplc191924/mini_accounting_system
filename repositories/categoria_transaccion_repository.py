from database.connection import get_connection
from models.categoria_transaccion import CategoriaTransaccion

class CategoriaTransaccionRepository:
    def _row_to_categoria(self, row) -> CategoriaTransaccion:
        """Convert a sqlite3.Row into a CategoriaTransaccion dataclass."""
        return CategoriaTransaccion(
            categoria_id=row["categoria_id"],
            categoria=row["categoria"]
        )

    def insert(self, record: CategoriaTransaccion) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO categoria_transacciones (
                categoria
            )
            VALUES (?);
            """

            values = (record.categoria,)

            cursor.execute(query, values)
            connection.commit()

            # Update the dataclass with the auto-generated ID
            record.categoria_id = cursor.lastrowid

    def get_by_id(self, record_id: int) -> CategoriaTransaccion | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 
                categoria_id,
                categoria
            FROM categoria_transacciones
            WHERE categoria_id = ?;
            """

            cursor.execute(query, (record_id,))
            row = cursor.fetchone()
            
            return self._row_to_categoria(row) if row else None
    
    def get_all(self) -> list[CategoriaTransaccion]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 
                categoria_id,
                categoria
            FROM categoria_transacciones;
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            
            return [self._row_to_categoria(row) for row in rows]
    
    def update(self, record: CategoriaTransaccion) -> None:
        # If a "categoria" instance hasn't been added to the database yet, raise:
        if record.categoria_id is None:
            raise ValueError("Cannot update the record: the object is not present in the database yet.")

        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            UPDATE categoria_transacciones
            SET 
                categoria = ?
            WHERE categoria_id = ?;
            """

            values = (
                record.categoria,
                record.categoria_id  # This key allows the update
            )

            cursor.execute(query, values)
            connection.commit()

