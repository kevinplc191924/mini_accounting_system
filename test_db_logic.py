from repositories.cuenta_repository import CuentaRepository
from repositories.factura_repository import FacturaRepository
from repositories.retencion_repository import RetencionRepository
from repositories.asiento_contable_repository import AsientoContableRepository
from repositories.categoria_transaccion_repository import CategoriaTransaccionRepository
from repositories.tercero_repository import TerceroRepository

def main():
    cuenta_repo = CuentaRepository()
    factura_repo = FacturaRepository()
    retencion_repo = RetencionRepository()
    asiento_repo = AsientoContableRepository()
    categoria_repo = CategoriaTransaccionRepository()
    tercero_repo = TerceroRepository()

    print("\n=== Terceros ===")
    for tercero in tercero_repo.get_all():
        print(tercero)

    print("\n=== Categorias de Transaccion ===")
    for cat in categoria_repo.get_all():
        print(cat)

    print("\n=== Cuentas ===")
    for cuenta in cuenta_repo.get_all():
        print(cuenta)

    print("\n=== Facturas ===")
    for factura in factura_repo.get_all():
        print(factura)

    print("\n=== Retenciones ===")
    for ret in retencion_repo.get_all():
        print(ret)

    print("\n=== Asientos Contables ===")
    for asiento in asiento_repo.get_all():
        print(asiento)

    # Demonstrate lookups
    print("\n=== Lookup by Factura ID ===")
    factura = factura_repo.get_by_id(1)
    print("Factura #1:", factura)

    print("\n=== Retenciones for Factura #1 ===")
    for ret in retencion_repo.list_by_invoice(1):
        print(ret)

    print("\n=== Asientos for Factura #1 ===")
    for asiento in asiento_repo.list_by_factura(1):
        print(asiento)

if __name__ == "__main__":
    main()
