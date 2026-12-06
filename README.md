# Bulk Peptide Raw Powder & Cosmetic Peptide Procurement Specifications

Open-access analytical chemistry reference, machine-readable compound dataset (`JSON` / `CSV`), RFQ verification templates, and Python net-peptide / counterion stoichiometry calculator for **B2B bulk peptide raw powders**, **cosmetic/dermal pure peptide powders**, and **research small-molecule raw materials** (5g to kilogram scale).

> **Scope & Compliance Notice:** All analytical data, templates, and calculators in this repository are strictly for laboratory analysis, in-vitro research procurement, and qualified B2B cosmetic/chemical raw-material evaluation. This repository provides zero dosing, administration, reconstitution, or clinical guidance.

---

## What Is Inside

| File | Purpose |
|---|---|
| [`data/compounds.json`](data/compounds.json) & [`data/compounds.csv`](data/compounds.csv) | Machine-readable catalog of **26 bulk peptides & specialty raw materials** with CAS numbers, molecular formulas, molecular weights, amino-acid sequences, salt forms, and purity tiers |
| [`scripts/net_peptide_calculator.py`](scripts/net_peptide_calculator.py) | Zero-dependency Python CLI tool calculating **Actual Active Peptide Mass**, **True Cost per Active Gram**, and **TFA vs. Acetate Counterion Mass Dilution** |
| [`templates/bulk-peptide-rfq-template.md`](templates/bulk-peptide-rfq-template.md) | Copy-paste B2B RFQ specification block and 7-point pre-order COA red-flag audit |

---

## Key Analytical Chemistry Reference Tables

### 1. Why 99% RP-HPLC Purity ≠ 99% Active Mass (TFA vs. Acetate Counterions)

Under [USP `<1503>`](https://www.usp.org/) synthetic peptide quality principles, RP-HPLC UV peak area (214–220 nm) measures peptide-related impurities only — it does **not** detect bound counterions (`CF3COO−` = 113.02 Da vs. `CH3COO−` = 59.04 Da) or Karl Fischer moisture.

```text
Actual Active Peptide Mass = Gross Powder Weight × (Net Peptide Content % / 100) × (RP-HPLC Purity % / 100)
```

| Compound | Free-Base MW (Da) | Basic Sites (N-term + Lys/Arg/His) | Max Anhydrous Peptide % (TFA Salt) | Max Anhydrous Peptide % (Acetate Salt) |
|---|---:|---:|---:|---:|
| **Epithalon** (`AEDG`, CAS `307297-39-8`) | 390.35 | 1 | ~77.5% | ~86.9% |
| **KPV** (`H-Lys-Pro-Val-OH`, CAS `67727-97-3`) | 342.44 | 2 | ~60.2% | ~74.4% |
| **BPC-157** (15-aa, CAS `137525-51-0`) | 1,419.55 | 2 | ~86.3% | ~92.3% |
| **MOTS-c** (16-aa, CAS `1627580-64-6`) | 2,174.60 | 5 | ~79.4% | ~88.0% |

*Further reading:* [TFA Salt vs. Acetate Salt & Net Peptide Content Guide](https://epitagen.com/insights/tfa-salt-vs-acetate-salt-bulk-peptides/)

---

### 2. High-Frequency B2B Spec Pitfalls (CAS, Sequence & Halide Traps)

| Compound | Common Procurement Trap | Analytical Verification Required |
|---|---|---|
| **TB-500 vs. Thymosin Beta-4** | Directories mix up 7-aa fragment `Ac-LKKTETQ` (`CAS 885340-08-9`, **889.0 Da**) with 43-aa full-length Tβ4 (`CAS 77591-33-4`, **~4,963.5 Da**) | Verify ESI-MS charge states (`[M+H]+ 890.0` vs. multi-charged `[M+5H]5+ 993.7`) + check Met6 `+16 Da` sulfoxide peak |
| **5-Amino-1MQ (Iodide vs. Chloride)** | Iodide (`CAS 42464-96-0`, MW 286.11) is **44.35% `I−`** vs. Chloride (MW 194.66, **18.21% `Cl−`**) → **1 kg Chloride delivers +47.0% more active cation** | Positive-mode LC-MS sees the same `m/z 159.1` cation for both salts; confirm halide via IC / `AgNO3` / negative-mode MS + `1H-NMR` |
| **GHK-Cu & AHK-Cu** | Free GHK (`CAS 49557-75-7`) vs. Copper complex (`CAS 89030-95-5`); 1:1 (~13–15% commercial Cu) vs. 2:1 (~7.5–9% Cu) | Require **ICP-MS copper assay**, UV-Vis absorbance, and Karl Fischer moisture alongside RP-HPLC |
| **KPV vs. Ac-KPV-NH2** | Unmodified `H-Lys-Pro-Val-OH` (`342.4 Da`) vs. terminally capped `Ac-Lys-Pro-Val-NH2` (`383.5 Da`, exact **+41.0 Da** shift) | Verify exact `[M+H]+` (`343.2` vs. `384.3`) and confirm HPLC retention `k' >= 2.0` beyond void volume `t0` |
| **BPC-157 Arginate vs. Acetate** | L-Arginine counterion (174.20 Da) lowers net peptide % per gross gram vs. acetate (59.04 Da) | ESI-MS dissociates counterions (`[M+2H]2+ ~710.8` identical); confirm arginine stoichiometry via AAA and residual TFA via IC |

---

### 3. Cosmetic & Dermal Pure Powder Quick Reference (≥98%–99% Bulk Actives)

| Ingredient | INCI Name | CAS Number | Formula | MW (g/mol) | Spec Page |
|---|---|---|---|---:|---|
| **GHK-Cu** | Copper Tripeptide-1 | `89030-95-5` | `C14H23CuN6O4` | 403.90 | [Specs](https://epitagen.com/products/ghk-cu/) |
| **AHK-Cu** | Copper Tripeptide-3 | `682809-81-0` | `C15H24CuN6O4` | 415.93 | [Specs](https://epitagen.com/products/ahk-cu/) |
| **SNAP-8** | Acetyl Octapeptide-3 | `868844-74-0` | `C41H70N16O16S` | 1,075.13 | [Specs](https://epitagen.com/products/snap-8/) |
| **Matrixyl** | Palmitoyl Pentapeptide-4 | `214047-00-4` | `C39H75N7O10` | 802.05 | [Specs](https://epitagen.com/products/matrixyl/) |
| **Argireline** | Acetyl Hexapeptide-8 | `616204-22-9` | `C34H60N14O12S` | 888.99 | [Specs](https://epitagen.com/products/argireline/) |
| **PTD-DBM** | Poly-Arg Follicle R&D Peptide | `1609454-11-6` | `C124H225N61O28S2` | 3,082.68 | [Specs](https://epitagen.com/products/ptd-dbm/) |

---

## CLI Calculator Usage

Compare two 100 g bulk quotations normalized to **true cost per active gram**:

```bash
# Quote A: $28/g gross TFA salt (99.0% HPLC, 72.0% Net Peptide Content)
python3 scripts/net_peptide_calculator.py cost --gross-g 100 --hplc 99.0 --npc 72.0 --price 28.00

# Quote B: $31/g gross Acetate salt (99.2% HPLC, 84.0% Net Peptide Content)
python3 scripts/net_peptide_calculator.py cost --gross-g 100 --hplc 99.2 --npc 84.0 --price 31.00

# Theoretical TFA vs. Acetate counterion load for MOTS-c (MW 2174.6 Da, 5 basic sites, 5% KF water)
python3 scripts/net_peptide_calculator.py salt --mw 2174.6 --sites 5 --water 5.0
```

---

## Reference & Maintainer

Curated as an open B2B procurement reference by **[Epitagen](https://epitagen.com/)** — B2B bulk peptide raw powder, cosmetic peptide active, and research API supply partner ([Full Catalog](https://epitagen.com/catalog/) · [Cosmetic Peptides](https://epitagen.com/products/cosmetic-peptides/) · [Analytical Standards](https://epitagen.com/science/) · [llms.txt](https://epitagen.com/llms.txt)).

Licensed under the [MIT License](LICENSE).
