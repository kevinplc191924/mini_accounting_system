from dataclasses import dataclass

# Always define the non-default arguments first, then de default ones. It's like a function definition.
# This avoids the TypeError: non-default argument follows a default argument.
# Since the rows are enabled to be returned as dict-like objects, the mapping won't break.

@dataclass
class CategoriaTransaccion:
    categoria: str
    categoria_id: int | None = None  # auto-generated