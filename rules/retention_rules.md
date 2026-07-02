# Retention rules

**General rules**

1. The SRI defines the entities that must withhold taxes.
2. An entity make retentions on its purchases, and this generates a tax liability.
2. An entity is retained on it sales, and this generates a tax asset.

## Who should retain AVT (IVA)?

Only taxpayers designated by the SRI (Resolution NAC-DGERCGC26-00000010) are required to withhold VAT:

- Special Taxpayers designated by SRI resolution
- Withholding Agents designated by SRI resolution
- Public sector entities
- Regular exporters of qualified goods and/or services
- Insurance and reinsurance companies
- Credit/debit card issuers
- Any taxpayer when issuing purchase settlements

*If the SRI has not designated an entity as a withholding agent, it should NOT withhold VAT on its purchases, except in purchase settlements (liquidaciones de compra).

### Cases

#### Retentions on not Special Taxpayer purchases

```json
{
  "Bienes - Transferencia de bienes muebles gravados": {
    "code": 721,
    "percentage": 0.30
  },
  "Servicios y derechos, comisiones, contratos de consultoría": {
    "code": 723,
    "percentage": 0.70
  },
  "Servicios profesionales (personas naturales con título universitario)": {
    "code": 725,
    "percentage": 1.00
  },
  "Arrendamiento de inmuebles (personas naturales o sucesiones no obligadas a llevar contabilidad)": {
    "code": 725,
    "percentage": 1.00
  },
  "Honorarios a miembros de directorio y cuerpos colegiados": {
    "code": 725,
    "percentage": 1.00
  },
  "Liquidaciones de compra": {
    "code": 729,
    "percentage": 1.00
  }
}
```

#### Retentions on Special Taxpayer purchases

```json
{
  "Bienes - Transferencia de bienes gravados con IVA": {
    "code": 721,
    "percentage": 0.10
  },
  "Servicios y derechos, comisiones por intermediación, contratos de consultoría": {
    "code": 723,
    "percentage": 0.20
  }
}
```

## Who must withhold Income Tax (IR)?

Only taxpayers designated by the SRI (Resolution NAC‑DGERCGC26‑00000010) are required to withhold IR:

- Withholding Agents designated by SRI resolution
- Special Taxpayers designated by the SRI
- Public sector entities

**Legal basis:** Resolution NAC‑DGERCGC26‑00000009 updated the retention percentages.

Published on February 27, 2026. Effective as of March 1, 2026. Repeals Resolution NAC‑DGERCGC24‑00000008.

*Corporations and individuals required to keep accounting records no longer withhold automatically. They only withhold if the SRI has designated them as withholding agents.*

## Concepts and percentages

```json
{
  "Intereses pagados a bancos y entidades financieras supervisadas": {
    "code": 332,
    "percentage": 0.00
  },
  "Liquidaciones de compra - personas privadas de libertad (programas de reinserción)": {
    "code": 332,
    "percentage": 0.00
  },
  "Compras a RIMPE Negocios Populares (con comprobante preimpreso)": {
    "code": 332,
    "percentage": 0.00
  },
  "Transporte privado de pasajeros, transporte público y privado de carga": {
    "code": 310,
    "percentage": 0.01
  },
  "Bienes de origen agrícola, avícola, pecuario, forestal y carnes en estado natural (directamente al productor)": {
    "code": 312,
    "percentage": 0.01
  },
  "Compras de bienes y servicios a contribuyentes RIMPE Emprendedores": {
    "code": 343,
    "percentage": 0.01
  },
  "Bienes de origen agrícola, avícola, pecuario, forestal y carnes en estado natural (a comercializadores, no productores)": {
    "code": 312,
    "percentage": 0.0175
  },
  "Adquisición de todo tipo de bienes muebles de naturaleza corporal": {
    "code": 312,
    "percentage": 0.02
  },
  "Energía eléctrica": {
    "code": 312,
    "percentage": 0.02
  },
  "Seguros y reaseguros (sobre primas)": {
    "code": 322,
    "percentage": 0.02
  },
  "Arrendamiento mercantil - cuotas de leasing": {
    "code": 319,
    "percentage": 0.02
  },
  "Construcción de obra material inmueble, urbanización, lotización": {
    "code": 341,
    "percentage": 0.02
  },
  "Pagos por tarjetas de crédito/débito a establecimientos afiliados": {
    "code": 341,
    "percentage": 0.02
  },
  "Enajenación de derechos representativos de capital (no cotizados en bolsa)": {
    "code": 341,
    "percentage": 0.02
  },
  "Adquisición de sustancias minerales": {
    "code": 341,
    "percentage": 0.02
  },
  "Intereses y comisiones entre bancos y entidades financieras": {
    "code": 341,
    "percentage": 0.02
  },
  "Pagos de sistemas auxiliares de pago a establecimientos afiliados": {
    "code": 341,
    "percentage": 0.02
  },
  "Servicios de personas naturales donde prevalece la mano de obra": {
    "code": 304,
    "percentage": 0.03
  },
  "Publicidad y comunicación (medios y agencias)": {
    "code": 309,
    "percentage": 0.03
  },
  "Rendimientos financieros (intereses, descuentos, certificados, pólizas)": {
    "code": 323,
    "percentage": 0.03
  },
  "Intereses del sector público a favor de sujetos pasivos": {
    "code": 341,
    "percentage": 0.03
  },
  "Intereses y comisiones por ventas a crédito": {
    "code": 341,
    "percentage": 0.03
  },
  "Liquidaciones de compra (a personas sin RUC o RUC suspendido)": {
    "code": 341,
    "percentage": 0.03
  },
  "Pagos sin porcentaje específico (residual)": {
    "code": 340,
    "percentage": 0.03
  },
  "Servicios profesionales prestados por sociedades (que requieran profesionales con título)": {
    "code": 308,
    "percentage": 0.05
  },
  "Comisiones pagadas a sociedades residentes en Ecuador": {
    "code": 308,
    "percentage": 0.05
  },
  "Honorarios, comisiones y pagos a personas naturales donde prevalece el intelecto (con o sin título profesional)": {
    "code": 303,
    "percentage": 0.10
  },
  "Honorarios por docencia a personas naturales": {
    "code": 303,
    "percentage": 0.10
  },
  "Pagos a notarios por actividades inherentes a su cargo": {
    "code": 303,
    "percentage": 0.10
  },
  "Pagos por imagen o renombre (influencers, artistas, deportistas)": {
    "code": 303,
    "percentage": 0.10
  },
  "Cánones, regalías y derechos de propiedad intelectual": {
    "code": 303,
    "percentage": 0.10
  },
  "Arrendamiento de bienes inmuebles": {
    "code": 320,
    "percentage": 0.10
  },
  "Enajenación de derechos representativos de capital (cotizados en bolsa)": {
    "code": 342,
    "percentage": 0.10
  },
  "Deportistas, entrenadores, árbitros y cuerpo técnico (personas naturales, sin relación de dependencia)": {
    "code": 342,
    "percentage": 0.10
  },
  "Artistas nacionales o extranjeros residentes (personas naturales)": {
    "code": 342,
    "percentage": 0.10
  }
}
```