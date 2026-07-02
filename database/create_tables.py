from connection import get_connection

with get_connection() as connection:
    cursor = connection.cursor()

    # Table "terceros": identify "proveedores", "clientes" or "ambos" in "tipo_tercero"
    create_terceros = (
        """
        CREATE TABLE IF NOT EXISTS terceros (
            tercero_id INTEGER PRIMARY KEY AUTOINCREMENT,
            ruc TEXT NOT NULL UNIQUE,
            razon_social TEXT NOT NULL,
            tipo_tercero TEXT NOT NULL
            CHECK(
                tipo_tercero IN (
                    'CLIENTE',
                    'PROVEEDOR',
                    'AMBOS'
                )
            ),
            agente_retencion BOOLEAN DEFAULT 0,
            contribuyente_especial BOOLEAN DEFAULT 0,
            rimpe BOOLEAN DEFAULT 0,
            fecha_verificacion DATE,
            activo BOOLEAN DEFAULT 1,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )

    # Table: "categoria_transacciones", to store transactions categories like "servicio profesional", "compra bienes", etc.
    create_categoria_transacciones = (
        """
        CREATE TABLE IF NOT EXISTS categoria_transacciones (
            categoria_id INTEGER PRIMARY KEY AUTOINCREMENT,
            categoria TEXT NOT NULL UNIQUE
        );
        """
    )

    # Table "facturas": identify "compra" and "venta" in "tipo_documento"
    # "clave_acceso" for future XML imports (more reliable identifier)
    create_facturas = (
        """
        CREATE TABLE IF NOT EXISTS facturas (
            factura_id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_factura TEXT NOT NULL,
            clave_acceso TEXT UNIQUE,
            tercero_id INTEGER NOT NULL,
            fecha_emision DATE NOT NULL,
            categoria_id INTEGER NOT NULL,
            subtotal_0 REAL DEFAULT 0
            CHECK(subtotal_0 >= 0),
            subtotal_15 REAL DEFAULT 0
            CHECK(subtotal_15 >= 0),
            iva REAL DEFAULT 0
            CHECK(iva >= 0),
            total REAL NOT NULL
            CHECK(total >= 0),
            tipo_documento TEXT NOT NULL
            CHECK(tipo_documento IN ('COMPRA', 'VENTA')),
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (tercero_id)
                REFERENCES terceros(tercero_id)
                ON DELETE RESTRICT
                ON UPDATE CASCADE,
            
            FOREIGN KEY (categoria_id)
                REFERENCES categoria_transacciones(categoria_id)
                ON DELETE RESTRICT
                ON UPDATE CASCADE
        );
        """
    )

    # Table "retenciones": store retention in another table, identifying "IVA"
    # and "RENTA" in "impuesto"
    create_retenciones = (
        """
        CREATE TABLE IF NOT EXISTS retenciones (
            retencion_id INTEGER PRIMARY KEY AUTOINCREMENT,
            factura_id INTEGER NOT NULL,
            impuesto TEXT NOT NULL
            CHECK(impuesto IN ('IVA', 'RENTA')),
            codigo_retencion TEXT,
            porcentaje REAL NOT NULL
            CHECK(porcentaje >= 0),
            base_imponible REAL NOT NULL
            CHECK(base_imponible >= 0),
            valor_retenido REAL NOT NULL
            CHECK(valor_retenido >= 0),
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (factura_id)
                REFERENCES facturas(factura_id)
                ON DELETE CASCADE
        );
        """
    )

    # Table "asientos_contables"
    create_asientos_contables = (
        """
        CREATE TABLE IF NOT EXISTS asientos_contables (
            asiento_id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha DATE NOT NULL,
            descripcion TEXT NOT NULL,
            cuenta_id INTEGER NOT NULL,  -- foreign key to chart of accounts (to be defined separately)
            debe REAL DEFAULT 0 CHECK(debe >= 0),
            haber REAL DEFAULT 0 CHECK(haber >= 0),
            factura_id INTEGER,          -- optional link to facturas
            retencion_id INTEGER,        -- optional link to retenciones
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (factura_id) REFERENCES facturas(factura_id) ON DELETE SET NULL,
            FOREIGN KEY (retencion_id) REFERENCES retenciones(retencion_id) ON DELETE SET NULL
            -- FOREIGN KEY (cuenta_id) REFERENCES cuentas(cuenta_id) ON DELETE RESTRICT
        );
        """
    )

    # Table "cuentas"
    create_table_cuentas = (
        """
        CREATE TABLE IF NOT EXISTS cuentas (
            cuenta_id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,           -- e.g., "1101" for Cash
            nombre TEXT NOT NULL,                  -- descriptive name
            tipo TEXT NOT NULL CHECK(tipo IN (
                'ACTIVO','PASIVO','PATRIMONIO','INGRESO','GASTO'
            )),
            descripcion TEXT,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
    )

    # Query execution
    tables = [
        create_terceros,
        create_categoria_transacciones,
        create_facturas,
        create_retenciones,
        create_asientos_contables,
        create_table_cuentas
    ]

    for table in tables:
        try:
            cursor.execute(table)
        except sqlite3.Error as e:
            print(f"Error creating table: {e}")

    # Save changes and show status
    connection.commit()
    print("Database successfully created.")
