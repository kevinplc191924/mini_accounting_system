from dataclasses import dataclass
from datetime import date, datetime

# Always define the non-default arguments first, then de default ones. It's like a function definition.
# This avoids the TypeError: non-default argument follows a default argument.
# Since the rows are enabled to be returned as dict-like objects, the mapping won't break.

@dataclass
class Tercero:
    ruc: str
    razon_social: str
    tipo_tercero: str
    tercero_id: int | None = None   # auto-generated
    agente_retencion: bool = False
    contribuyente_especial: bool = False
    rimpe: bool = False
    fecha_verificacion: date | None = None
    activo: bool = True
    fecha_registro: datetime | None = None  # auto-generated timestamp