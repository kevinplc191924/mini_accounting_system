from database.connection import get_connection
from models.tercero import Tercero

class TerceroRepository:
    def _row_to_tercero(self, row) -> Tercero:
        """Convert a sqlite3.Row into a Tercero dataclass."""
        return Tercero(
            tercero_id=row["tercero_id"],
            ruc=row["ruc"],
            razon_social=row["razon_social"],
            tipo_tercero=row["tipo_tercero"],
            agente_retencion=row["agente_retencion"],
            contribuyente_especial=row["contribuyente_especial"],
            rimpe=row["rimpe"],
            fecha_verificacion=row["fecha_verificacion"],
            activo=row["activo"],
            fecha_registro=row["fecha_registro"]
        )

    def insert(self, record: Tercero) -> int:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            INSERT INTO terceros (
                ruc,
                razon_social,
                tipo_tercero,
                agente_retencion,
                contribuyente_especial,
                rimpe,
                fecha_verificacion,
                activo
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?);
            """

            values = (
                record.ruc,
                record.razon_social,
                record.tipo_tercero,
                record.agente_retencion,
                record.contribuyente_especial,
                record.rimpe,
                record.fecha_verificacion,
                record.activo
            )

            cursor.execute(query, values)
            connection.commit()

            # Update the dataclass with the auto-generated ID
            record.tercero_id = cursor.lastrowid
            return cursor.lastrowid

    def get_by_id(self, record_id: int) -> Tercero | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 
                tercero_id,
                ruc,
                razon_social,
                tipo_tercero,
                agente_retencion,
                contribuyente_especial,
                rimpe,
                fecha_verificacion,
                activo,
                fecha_registro
            FROM terceros
            WHERE tercero_id = ?;
            """

            cursor.execute(query, (record_id,))
            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_tercero(row)

    def get_by_ruc(self, ruc: str) -> Tercero | None:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 
                tercero_id,
                ruc,
                razon_social,
                tipo_tercero,
                agente_retencion,
                contribuyente_especial,
                rimpe,
                fecha_verificacion,
                activo,
                fecha_registro
            FROM terceros
            WHERE ruc = ?;
            """

            cursor.execute(query, (ruc,))
            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_tercero(row)
    
    def get_all(self) -> list[Tercero]:
        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            SELECT 
                tercero_id,
                ruc,
                razon_social,
                tipo_tercero,
                agente_retencion,
                contribuyente_especial,
                rimpe,
                fecha_verificacion,
                activo,
                fecha_registro
            FROM terceros;
            """

            cursor.execute(query)
            rows = cursor.fetchall()

            return [self._row_to_tercero(row) for row in rows]
    
    def update(self, record: Tercero) -> None:
        # If a "tercero" instance hasn't been added to the database yet, raise:
        if record.tercero_id is None:
            raise ValueError("Cannot update the record: the object is not present in the database yet.")

        with get_connection() as connection:
            cursor = connection.cursor()

            query = """
            UPDATE terceros
            SET 
                ruc = ?,
                razon_social = ?,
                tipo_tercero = ?,
                agente_retencion = ?,
                contribuyente_especial = ?,
                rimpe = ?,
                fecha_verificacion = ?,
                activo = ?
            WHERE tercero_id = ?;
            """

            values = (
                record.ruc,
                record.razon_social,
                record.tipo_tercero,
                record.agente_retencion,
                record.contribuyente_especial,
                record.rimpe,
                record.fecha_verificacion,
                record.activo,
                record.tercero_id  # This key allows the update
            )

            cursor.execute(query, values)
            connection.commit()

    def deactivate(self, record: Tercero) -> None:
        record.activo = False
        self.update(record)

    def activate(self, record: Tercero) -> None:
        record.activo = True
        self.update(record)

    def exists_by_ruc(self, ruc: str) -> bool:
        with get_connection() as connection:
            cursor = connection.cursor()

            # Check existence instead of the full row
            query = """
            SELECT 1
            FROM terceros
            WHERE ruc = ?;
            """
            
            cursor.execute(query, (ruc,))

            return cursor.fetchone() is not None


