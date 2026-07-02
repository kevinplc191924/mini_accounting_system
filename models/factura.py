from dataclasses import dataclass
from datetime import date, datetime
from typing import Literal

# Always define the non-default arguments first, then de default ones. It's like a function definition.
# This avoids the TypeError: non-default argument follows a default argument.
# Since the rows are enabled to be returned as dict-like objects, the mapping won't break.

@dataclass
class Factura:
    categoria_id: int
    fecha_emision: date
    tercero_id: int
    numero_factura: str
    tipo_documento: Literal["COMPRA", "VENTA"]  # restricted values
    factura_id: int | None = None  # auto-generated
    clave_acceso: str | None = None
    subtotal_0: float = 0.0
    subtotal_15: float = 0.0
    iva: float = 0.0
    total: float = 0.0
    fecha_registro: datetime | None = None  # auto-generated timestamp
