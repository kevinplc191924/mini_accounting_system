from database.connection import get_connection
from models.cuenta import Cuenta

class CuentaRepository:
    def _row_to_cuenta(self, row) -> Cuenta:
        """Convert a sqlite3.Row into a Cuenta dataclass."""
        return Cuenta(
            cuenta_id=row["cuenta_id"],
            codigo=row["codigo"],
            nombre=row["nombre"],
            tipo=row["tipo"],
            descripcion=row["descripcion"],
            fecha_registro=row["fecha_registro"]
        )

    def insert(self, record: Cuenta) -> int:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO cuentas (
                codigo,
                nombre,
                tipo,
                descripcion
            )
            VALUES (?, ?, ?, ?);
            """

            values = (
                record.codigo,
                record.nombre,
                record.tipo,
                record.descripcion
            )

            cursor.execute(query, values)
            connection.commit()

            # Update dataclass with auto-generated ID
            record.cuenta_id = cursor.lastrowid
            
            return cursor.lastrowid

    def get_by_id(self, record_id: int) -> Cuenta | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                cuenta_id,
                codigo,
                nombre,
                tipo,
                descripcion,
                fecha_registro
            FROM cuentas
            WHERE cuenta_id = ?;
            """

            cursor.execute(query, (record_id,))
            row = cursor.fetchone()
            
            return self._row_to_cuenta(row) if row else None

    def get_by_codigo(self, codigo: str) -> Cuenta | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                cuenta_id,
                codigo,
                nombre,
                tipo,
                descripcion,
                fecha_registro
            FROM cuentas
            WHERE codigo = ?;
            """

            cursor.execute(query, (codigo,))
            row = cursor.fetchone()
            
            return self._row_to_cuenta(row) if row else None

    def get_all(self) -> list[Cuenta]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT
                cuenta_id,
                codigo,
                nombre,
                tipo,
                descripcion,
                fecha_registro
            FROM cuentas;
            """

            cursor.execute(query)
            rows = cursor.fetchall()
            
            return [self._row_to_cuenta(row) for row in rows]

    def update(self, record: Cuenta) -> None:
        # If a "cuenta" instance hasn't been added to the database yet, raise:
        if record.cuenta_id is None:
            raise ValueError("Cannot update: the object is not present in the database yet.")

        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            UPDATE cuentas
            SET
                codigo = ?,
                nombre = ?,
                tipo = ?,
                descripcion = ?
            WHERE cuenta_id = ?;
            """

            values = (
                record.codigo,
                record.nombre,
                record.tipo,
                record.descripcion,
                record.cuenta_id
            )

            cursor.execute(query, values)
            connection.commit()

    def delete_by_id(self, record_id: int) -> None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            DELETE FROM cuentas
            WHERE cuenta_id = ?;
            """

            cursor.execute(query, (record_id,))
            connection.commit()

    def exists_by_codigo(self, codigo: str) -> bool:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 1
            FROM cuentas
            WHERE codigo = ?;
            """

            cursor.execute(query, (codigo,))
            
            return cursor.fetchone() is not None
