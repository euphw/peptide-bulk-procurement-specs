#!/usr/bin/env python3
"""
Bulk Peptide Net Content & True Active-Gram Cost Calculator (RUO / Analytical Tool)

Computes actual active peptide mass and true cost per active gram from:
  - Gross lyophilized powder weight (g)
  - RP-HPLC chromatographic purity (%)
  - Net peptide content / assay (%) from AAA or CHN elemental analysis
  - Quoted gross price per gram (USD)

Also computes theoretical anhydrous counterion mass fraction for TFA (113.02 Da)
vs. Acetate (59.04 Da) salts, and small-molecule halide normalization (e.g. 5-Amino-1MQ
Iodide 286.11 Da vs. Chloride 194.66 Da).

Reference documentation: https://epitagen.com/insights/tfa-salt-vs-acetate-salt-bulk-peptides/
"""

import argparse
import sys

TFA_MW = 113.02
ACETATE_MW = 59.04


def active_mass_and_cost(gross_g: float, hplc_pct: float, npc_pct: float, price_per_g: float | None = None):
    active_g = gross_g * (npc_pct / 100.0) * (hplc_pct / 100.0)
    result = {
        "gross_weight_g": round(gross_g, 4),
        "hplc_purity_pct": hplc_pct,
        "net_peptide_content_pct": npc_pct,
        "active_peptide_mass_g": round(active_g, 4),
    }
    if price_per_g is not None and active_g > 0:
        total_cost = gross_g * price_per_g
        result["total_quote_usd"] = round(total_cost, 2)
        result["true_cost_per_active_g_usd"] = round(total_cost / active_g, 2)
    return result


def theoretical_salt_fraction(free_base_mw: float, basic_sites: int, water_pct: float = 5.0):
    tfa_total = free_base_mw + basic_sites * TFA_MW
    ac_total = free_base_mw + basic_sites * ACETATE_MW
    tfa_anhydrous = (free_base_mw / tfa_total) * 100.0
    ac_anhydrous = (free_base_mw / ac_total) * 100.0
    dry_factor = 1.0 - (water_pct / 100.0)
    return {
        "free_base_mw": free_base_mw,
        "basic_sites": basic_sites,
        "assumed_kf_water_pct": water_pct,
        "tfa_salt_max_npc_anhydrous_pct": round(tfa_anhydrous, 2),
        "tfa_salt_est_npc_with_water_pct": round(tfa_anhydrous * dry_factor, 2),
        "acetate_salt_max_npc_anhydrous_pct": round(ac_anhydrous, 2),
        "acetate_salt_est_npc_with_water_pct": round(ac_anhydrous * dry_factor, 2),
        "acetate_active_mass_gain_pct": round(((ac_anhydrous / tfa_anhydrous) - 1.0) * 100.0, 2),
    }


def main():
    parser = argparse.ArgumentParser(description="Bulk peptide net content & true active-gram cost calculator.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("cost", help="Calculate active peptide mass and true cost per active gram")
    p1.add_argument("--gross-g", type=float, required=True, help="Gross lyophilized powder mass in grams")
    p1.add_argument("--hplc", type=float, required=True, help="RP-HPLC purity percentage (e.g. 99.2)")
    p1.add_argument("--npc", type=float, required=True, help="Net peptide content / assay percentage (e.g. 84.0)")
    p1.add_argument("--price", type=float, default=None, help="Quoted gross price per gram in USD")

    p2 = sub.add_parser("salt", help="Compare theoretical TFA vs. Acetate salt mass fraction")
    p2.add_argument("--mw", type=float, required=True, help="Free-base peptide molecular weight (Da)")
    p2.add_argument("--sites", type=int, required=True, help="Number of basic sites (N-terminus + Lys + Arg + His)")
    p2.add_argument("--water", type=float, default=5.0, help="Assumed Karl Fischer moisture %% (default: 5.0)")

    args = parser.parse_args()
    if args.cmd == "cost":
        res = active_mass_and_cost(args.gross_g, args.hplc, args.npc, args.price)
    else:
        res = theoretical_salt_fraction(args.mw, args.sites, args.water)

    for k, v in res.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    sys.exit(main())
