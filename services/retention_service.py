from models.retencion import Retencion
from models.factura import Factura
from models.tercero import Tercero

class RetentionService:
    def calculate(
        self,
        invoice: Factura,
        third_party: Tercero,
        withholding_agent: True  # Entity taxpayer status which makes the retentions
    ) -> list[Retencion]:
        ...
