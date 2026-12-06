# B2B Bulk Peptide Raw Powder RFQ & COA Verification Template

> **Intended Use Notice:** Standard B2B procurement template for unformulated bulk research peptides, small-molecule research APIs, and concentrated cosmetic/dermal raw powders. Not for clinical, diagnostic, or human consumption instructions.

## 1. Copy-Paste RFQ Specification Block

```text
Subject: B2B Bulk Raw Powder RFQ — [Compound Name] (CAS [Number]) — [Quantity]

1. Material Identity
   - Compound Name / INCI: [e.g., BPC-157 / Copper Tripeptide-1 / Epithalon]
   - CAS Number: [e.g., 137525-51-0 / 89030-95-5 / 307297-39-8]
   - Exact Sequence / Modification: [e.g., Ac-LKKTETQ (7-aa) vs. Full-Length TB4 (43-aa)]
   - Counterion / Salt Form: [Acetate / Arginate / Chloride / Iodide / 1:1 Cu Complex — specify explicitly]

2. Analytical Acceptance Criteria
   - Minimum RP-HPLC Purity: [>=98.0% / >=99.0% at 214-220 nm]
   - Maximum Single Impurity: [<=0.5% / <=1.0%]
   - Identity Confirmation: [LC-MS observed vs. theoretical m/z; 1H-NMR for small molecules]
   - Optional Add-On Scope: [Net Peptide Content (AAA/CHN) / Karl Fischer Water / Residual TFA IC (<0.5%) / ICP-MS Cu Assay / BET Endotoxin]

3. Commercial & Logistics Scope
   - Evaluation Sample: [1g - 5g with written Lot-Hold window]
   - Target Bulk Tier: [50g / 100g / 500g / 1kg staged release]
   - Weight Basis: [Gross powder weight vs. Net active peptide weight]
   - Packaging: [Nitrogen-purged aluminum foil barrier pouch / desiccated amber glass jar]
   - Fulfillment Preference: [Partner U.S. cold-chain stock vs. Direct China/HK air dispatch]
   - Destination Country / State: [Destination]
```

## 2. Pre-Order COA Red-Flag Audit (7 Checks)

1. **Lot Number Continuity:** Exact batch ID matches Proforma Invoice, COA, RP-HPLC chromatogram, LC-MS spectrum, and physical container label.
2. **Uncropped Chromatogram Metadata:** Method column (C18/HILIC), mobile phase gradient, UV wavelength (214–220 nm), injection date, and retention factor (`k' >= 2.0` beyond void volume `t0`).
3. **Purity vs. Net Peptide Content:** Never equate 99% RP-HPLC peak area with 99% active mass; check counterion weight and Karl Fischer moisture.
4. **Counterion Verification Beyond LC-MS:** Positive-mode ESI-MS dissociates counterions (e.g., BPC-157 acetate/arginate show the same peptide ion; 5-Amino-1MQ iodide/chloride show the same `m/z 159.1` cation). Confirm salt via Ion Chromatography, AAA, or halide assay.
5. **Copper Complex Stoichiometry (GHK-Cu / AHK-Cu):** Verify CAS (`89030-95-5` vs. free peptide `49557-75-7`) and ICP-MS copper content (1:1 ~13–15% commercial Cu vs. 2:1 ~7.5–9% Cu).
6. **Independent Third-Party Testing:** Verify Janoshik Task # + 12-character Unique Key via public portal or verify ISO/IEC 17025 lab Scope of Accreditation under an ILAC-MRA signatory (A2LA/ANAB/UKAS).
7. **Sample-to-Bulk Lot Hold:** Lock the master batch in writing while testing a 1g–5g sample before releasing 100g–1kg+ bulk funds.

---
Maintained as an open B2B analytical reference alongside [Epitagen Vendor Vetting & Analytical Standards](https://epitagen.com/vendor-vetting/).
