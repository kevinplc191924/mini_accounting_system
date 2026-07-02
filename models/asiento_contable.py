from dataclasses import dataclass
from datetime import date, datetime

# Always define the non-default arguments first, then de default ones. It's like a function definition.
# This avoids the TypeError: non-default argument follows a default argument.
# Since the rows are enabled to be returned as dict-like objects, the mapping won't break.

@dataclass
class AsientoContable:
    cuenta_id: int  # foreign key to chart of accounts
    fecha: date
    descripcion: str
    asiento_id: int | None = None  # auto-generated
    debe: float = 0.0
    haber: float = 0.0
    factura_id: int | None = None  # optional link to factura
    retencion_id: int | None = None  # optional link to retencion
    fecha_registro: datetime | None = None  # auto-generated timestamp
