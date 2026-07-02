from dataclasses import dataclass
from datetime import datetime
from typing import Literal

# Always define the non-default arguments first, then de default ones. It's like a function definition.
# This avoids the TypeError: non-default argument follows a default argument.
# Since the rows are enabled to be returned as dict-like objects, the mapping won't break.

@dataclass
class Retencion:
    factura_id: int
    porcentaje: float
    base_imponible: float
    valor_retenido: float
    impuesto: Literal["IVA", "RENTA"]  # restricted values
    retencion_id: int | None = None  # auto-generated
    codigo_retencion: str | None = None
    fecha_registro: datetime | None = None  # auto-generated timestamp