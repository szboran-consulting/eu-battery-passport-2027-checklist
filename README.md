# EU Battery Passport 2027 Compliance Checklist (Regulation (EU) 2023/1542)

> Bilingual (English / 中文) open-source reference for battery manufacturers, e-bike/e-scooter OEMs, balcony solar & energy storage brands, and Amazon EU / cross-border exporters preparing for the **February 18, 2027** EU Digital Battery Passport deadline.

- **Interactive 30-Second Applicability Checker (English)**: [https://www.szboran.cn/en/battery-passport-checker/](https://www.szboran.cn/en/battery-passport-checker/)
- **Full English Guide**: [https://www.szboran.cn/en/eu-battery-passport-2027/](https://www.szboran.cn/en/eu-battery-passport-2027/)
- **中文 300+ 硬件品类实操专题库**: [https://www.szboran.cn/guide/topic/battery-passport/](https://www.szboran.cn/guide/topic/battery-passport/)
- **繁體中文專區**: [https://www.szboran.cn/zh-hant/eu-battery-passport-2027/](https://www.szboran.cn/zh-hant/eu-battery-passport-2027/)

---

## 1. Applicability Scope Matrix (Effective Feb 18, 2027)

| Battery Category | Regulation (EU) 2023/1542 Art. 77 Passport | Typical Export SKUs | Parallel Mandatory Compliance |
|---|---|---|---|
| **EV Batteries** | **Mandatory** | Electric vehicles, PHEV traction packs | Carbon footprint declaration, supply-chain due diligence, EU Battery EPR |
| **LMT Batteries** | **Mandatory (all capacities)** | E-bikes, e-scooters, electric mopeds (<= 25 kg) | National Battery EPR (DE EAR, FR IDU, ES, IT, PL), EU Authorized Representative, UN 38.3, CE |
| **Industrial Batteries > 2 kWh** | **Mandatory (rechargeable > 2 kWh)** | Balcony solar storage, home ESS, portable power stations > 2 kWh, AGV & forklift packs | Annex XIII 3-tier access architecture, BMS SoH telemetry, National Battery EPR |
| **Portable & SLI Batteries (<= 2 kWh)** | Exempt from Digital Passport | Power banks, laptops, cordless tools, automotive starter batteries | National Battery EPR, CE marking, crossed-out bin & QR label schedule, removability rules |

---

## 2. Statutory Timeline (2024–2028)

| Milestone Date | Key Requirement (Subject to Official EU Delegated & Implementing Acts) |
|---|---|
| **Aug 18, 2024** | CE conformity assessment, EU Declaration of Conformity, safety & performance rules |
| **Aug 18, 2025** | Extended Producer Responsibility (Battery EPR) across EU Member States & supply-chain due diligence obligations |
| **Feb 18, 2027** | **Mandatory Digital Battery Passport + permanent QR Code** for EV, LMT, and rechargeable industrial batteries > 2 kWh |
| **Aug 18, 2028** | Minimum recycled content thresholds documentation (cobalt, lead, lithium, nickel) |

---

## 3. Annex XIII Three-Tier Data Access Model

1. **Publicly Accessible Layer**: Manufacturer & operator identification, battery category, model/batch/serial identifier, manufacturing date & place, chemistry, nominal voltage/capacity, carbon footprint performance class, EU Declaration of Conformity.
2. **Legitimate-Interest Layer (Repairers, Remanufacturers, Recyclers)**: Detailed cell/module composition, disassembly manuals, spare-part catalogs, safety & extinguishing procedures, BMS diagnostics.
3. **Restricted Regulatory & Notified-Body Layer**: Complete test reports, conformity assessment certificates, notified-body audit verification records.

---

## 4. Related Open Compliance Tools

- **Online VAT / EORI / EPR Verification Hub (EU VIES, EOS, UK HMRC, France ADEME)**: [https://www.szboran.cn/tools/](https://www.szboran.cn/tools/)
- **European 16-Country VAT & 25-Country EPR Matrix**: [https://www.szboran.cn/en/eu-vat-epr-compliance/](https://www.szboran.cn/en/eu-vat-epr-compliance/)
- **France SAS / SARL Local Entity Guide for EU Marketplaces**: [https://www.szboran.cn/en/france-company-formation/](https://www.szboran.cn/en/france-company-formation/)

---

## Disclaimer

Compiled for educational and compliance planning purposes from published EU legal texts (`EUR-Lex` Regulation (EU) 2023/1542). Final technical specifications and registration lead times remain subject to official European Commission implementing acts and national authority review. Maintained by [Boran Consulting (柏然咨询)](https://www.szboran.cn/).

## Machine-Readable Datasets (`data/`)

- [`data/battery-passport-2027-schema.json`](./data/battery-passport-2027-schema.json)
- [`data/milestones-2024-2028.csv`](./data/milestones-2024-2028.csv)
## Python CLI Tool (Zero Dependencies)

Check Regulation (EU) 2023/1542 Battery Passport applicability directly from the terminal:

```bash
python3 scripts/check_battery_passport.py --category industrial --kwh 2.048
python3 scripts/check_battery_passport.py --category lmt --kwh 0.5 --json
python3 scripts/check_battery_passport.py --list-categories
```

Interactive web checker: https://www.szboran.cn/en/battery-passport-checker/

## Aligned European & ISO Technical Standards

| Standard / Specification | Compliance & Engineering Scope |
|---|---|
| **Regulation (EU) 2023/1542** (Art. 77 & Annex XIII) | Legal mandate effective **February 18, 2027** for EV, LMT (e-bike / e-scooter), and industrial batteries **> 2 kWh** (balcony solar storage, home ESS, portable power stations > 2 kWh). |
| **DIN DKE SPEC 99100** | Structured Battery Passport data attribute specification (public, legitimate-interest repairer/recycler, and authority/notified-body access tiers). |
| **CEN-CENELEC JTC 24 (EN 18216–EN 18223)** | Harmonized European standards for Digital Product Passport (DPP) identifiers, data carriers, registry resolvers, and API security. |
| **ISO/IEC 15459** & **ISO/IEC 18004** | Per-unit Unique Identifier (UID) serialization and durable physical QR code carrier printed on the battery casing. |

- 20 Hardware & Technical Deep-Dives (balcony solar, e-bikes, home ESS, marine/RV LiFePO4): https://www.szboran.cn/en/eu-battery-passport-2027/
