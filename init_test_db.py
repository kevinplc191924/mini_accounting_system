import os
from datetime import date
from database.connection import get_connection

def init_db():
    # use get_connection so foreign keys, row_factory, and converters are active
    with get_connection() as connection:
        cursor = connection.cursor()

        # Drop old tables if they exist
        cursor.executescript("""
        DROP TABLE IF EXISTS asientos_contables;
        DROP TABLE IF EXISTS cuentas;
        DROP TABLE IF EXISTS retenciones;
        DROP TABLE IF EXISTS facturas;
        DROP TABLE IF EXISTS terceros;
        DROP TABLE IF EXISTS categoria_transacciones;
        """)

        # Recreate schema
        cursor.executescript("""
        CREATE TABLE terceros (
            tercero_id INTEGER PRIMARY KEY AUTOINCREMENT,
            ruc TEXT NOT NULL UNIQUE,
            razon_social TEXT NOT NULL,
            tipo_tercero TEXT NOT NULL,
            agente_retencion BOOLEAN DEFAULT 0,
            contribuyente_especial BOOLEAN DEFAULT 0,
            rimpe BOOLEAN DEFAULT 0,
            fecha_verificacion DATE,
            activo BOOLEAN DEFAULT 1,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE categoria_transacciones (
            categoria_id INTEGER PRIMARY KEY AUTOINCREMENT,
            categoria TEXT NOT NULL UNIQUE
        );

        CREATE TABLE facturas (
            factura_id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_factura TEXT NOT NULL,
            clave_acceso TEXT NOT NULL UNIQUE,
            tercero_id INTEGER NOT NULL,
            fecha_emision DATE NOT NULL,
            categoria_id INTEGER NOT NULL,
            subtotal_0 REAL DEFAULT 0,
            subtotal_15 REAL DEFAULT 0,
            iva REAL DEFAULT 0,
            total REAL NOT NULL,
            tipo_documento TEXT NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (tercero_id) REFERENCES terceros(tercero_id) ON DELETE RESTRICT,
            FOREIGN KEY (categoria_id) REFERENCES categoria_transacciones(categoria_id) ON DELETE RESTRICT
        );

        CREATE TABLE retenciones (
            retencion_id INTEGER PRIMARY KEY AUTOINCREMENT,
            factura_id INTEGER NOT NULL,
            impuesto TEXT NOT NULL,
            codigo_retencion TEXT NOT NULL,
            porcentaje REAL NOT NULL,
            base_imponible REAL NOT NULL,
            valor_retenido REAL NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (factura_id) REFERENCES facturas(factura_id) ON DELETE CASCADE
        );

        CREATE TABLE cuentas (
            cuenta_id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            tipo TEXT NOT NULL CHECK(tipo IN ('ACTIVO','PASIVO','PATRIMONIO','INGRESO','GASTO')),
            descripcion TEXT,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE asientos_contables (
            asiento_id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            descripcion TEXT NOT NULL,
            cuenta_id INTEGER NOT NULL,
            debe REAL DEFAULT 0 CHECK(debe >= 0),
            haber REAL DEFAULT 0 CHECK(haber >= 0),
            factura_id INTEGER,
            retencion_id INTEGER,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (cuenta_id) REFERENCES cuentas(cuenta_id) ON DELETE RESTRICT,
            FOREIGN KEY (factura_id) REFERENCES facturas(factura_id) ON DELETE SET NULL,
            FOREIGN KEY (retencion_id) REFERENCES retenciones(retencion_id) ON DELETE SET NULL
        );
        """)

        # Insert sample data
        cursor.execute("INSERT INTO terceros (ruc, razon_social, tipo_tercero) VALUES (?, ?, ?);",
                       ("1790012345001", "Proveedor Ejemplo S.A.", "PROVEEDOR"))

        cursor.execute("INSERT INTO categoria_transacciones (categoria) VALUES (?);",
                       ("COMPRA",))

        cursor.execute("INSERT INTO cuentas (codigo, nombre, tipo, descripcion) VALUES (?, ?, ?, ?);",
                       ("1101", "Caja", "ACTIVO", "Efectivo en caja"))

        cursor.execute("INSERT INTO facturas (numero_factura, clave_acceso, tercero_id, fecha_emision, categoria_id, subtotal_15, iva, total, tipo_documento) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);",
                       ("F001-000123", "ABC123XYZ", 1, date.today().isoformat(), 1, 100.0, 15.0, 115.0, "COMPRA"))

        cursor.execute("INSERT INTO retenciones (factura_id, impuesto, codigo_retencion, porcentaje, base_imponible, valor_retenido) VALUES (?, ?, ?, ?, ?, ?);",
                       (1, "RENTA", "332", 1.0, 100.0, 1.0))

        cursor.execute("INSERT INTO asientos_contables (fecha, descripcion, cuenta_id, debe, haber, factura_id, retencion_id) VALUES (?, ?, ?, ?, ?, ?, ?);",
                       (date.today().isoformat(), "Compra con retención", 1, 115.0, 0.0, 1, 1))

        connection.commit()

if __name__ == "__main__":
    init_db()
    print("Test database initialized with sample data.")

