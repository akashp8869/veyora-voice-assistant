
# DOC-029 — VEY-DAT-029: Product Master Dataset

**Company:** Veyora Home Technologies Private Limited  
**Version:** 1.0  
**Status:** APPROVED  
**Category:** DATASET  
**Document Owner:** Product Operations

## 1. Purpose

Define the initial fictional product master dataset used by the Veyora Voice Support Agent.

These are seed records for the project and are not intended to represent a complete production database.

## 2. Product Schema

| Field | Type | Description |
|---|---|---|
| product_id | UUID | Internal product identifier |
| sku | VARCHAR | Unique stock keeping unit |
| model_number | VARCHAR | Manufacturer model |
| product_name | VARCHAR | Display name |
| category | VARCHAR | Appliance category |
| specifications | JSONB | Approved specifications |
| standard_warranty_months | INTEGER | Standard warranty duration |
| status | VARCHAR | ACTIVE or DISCONTINUED |

## 3. Seed Records

| Product ID | SKU | Model | Category | Warranty |
|---|---|---|---|---:|
| PRD-001 | REF-335-DG | ChillPro 335 | REFRIGERATOR | 24 months |
| PRD-002 | WM-800-FL | WashCare 8 | WASHING_MACHINE | 24 months |
| PRD-003 | AC-15-INV | CoolAir 1.5T | AIR_CONDITIONER | 12 months |
| PRD-004 | MW-28-CV | HeatWave 28 | MICROWAVE | 12 months |
| PRD-005 | DW-14-FS | AquaClean 14 | DISHWASHER | 24 months |

## 4. Warranty Data Handling

Additional component warranties must be stored separately from standard warranty coverage.

The standard warranty duration in this dataset must not be interpreted as component-level or extended warranty coverage.

## 5. Data Management Rules

- Product identifiers must be unique.
- SKU values should be unique.
- Product specifications must come from approved product information.
- Product status must be maintained as ACTIVE or DISCONTINUED.
- Warranty coverage must be retrieved from the relevant warranty records.
- The AI assistant must not invent product specifications or warranty terms.

## 6. Usage by the Voice Support Agent

The product master dataset supports:

- Product identification.
- Model and category lookup.
- Product specification retrieval.
- Product-to-category mapping.
- Linking products to customer registrations, orders and warranty records.
