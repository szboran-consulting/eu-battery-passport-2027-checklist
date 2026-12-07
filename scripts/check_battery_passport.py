#!/usr/bin/env python3
"""
EU Battery Passport 2027 Applicability & Annex XIII CLI Checker
Regulation (EU) 2023/1542 | Maintained by Boran Consulting (https://www.szboran.cn/)
"""
import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "battery-passport-2027-schema.json"


def load_schema():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def evaluate(category: str, capacity_kwh: float, rechargeable: bool):
    cat = category.strip().lower()
    if cat in {"ev", "phev"}:
        matched = "EV"
        required = True
        reason = "All EV / PHEV traction batteries require a Digital Battery Passport from Feb 18, 2027."
    elif cat in {"lmt", "ebike", "e-bike", "escooter", "e-scooter"}:
        matched = "LMT"
        required = True
        reason = "All LMT batteries (e-bikes, e-scooters, <= 25 kg) require a Digital Battery Passport from Feb 18, 2027 regardless of kWh."
    elif cat in {"industrial", "ess", "storage", "solar", "powerstation"}:
        if rechargeable and capacity_kwh > 2.0:
            matched = "Industrial > 2 kWh"
            required = True
            reason = f"Rechargeable industrial battery ({capacity_kwh:.2f} kWh > 2.0 kWh) requires a Digital Battery Passport from Feb 18, 2027."
        else:
            matched = "Industrial <= 2 kWh"
            required = False
            reason = "Industrial batteries <= 2 kWh or non-rechargeable are exempt from Art. 77 Passport; national Battery EPR + CE + labeling still apply."
    elif cat in {"sli", "starter"}:
        matched = "SLI"
        required = False
        reason = "SLI batteries are exempt from Art. 77 Passport; national Battery EPR + CE + labeling still apply."
    else:
        matched = "Portable"
        required = False
        reason = "Portable batteries (<= 5 kg) are exempt from Art. 77 Passport; national Battery EPR + CE + removability rules still apply."

    return {
        "regulation": "Regulation (EU) 2023/1542",
        "mandatory_date": "2027-02-18",
        "matched_category": matched,
        "capacity_kwh": capacity_kwh,
        "rechargeable": rechargeable,
        "battery_passport_required": required,
        "national_battery_epr_required": True,
        "reason": reason,
        "interactive_checker": "https://www.szboran.cn/en/battery-passport-checker/",
        "full_guide": "https://www.szboran.cn/en/eu-battery-passport-2027/",
    }


def main():
    parser = argparse.ArgumentParser(
        description="Check EU Battery Passport 2027 applicability under Regulation (EU) 2023/1542."
    )
    parser.add_argument(
        "--category",
        choices=["ev", "lmt", "industrial", "portable", "sli"],
        help="Battery category (ev, lmt, industrial, portable, sli).",
    )
    parser.add_argument(
        "--kwh",
        type=float,
        default=0.0,
        help="Battery rated energy capacity in kWh (e.g. 2.048 for 2,048 Wh).",
    )
    parser.add_argument(
        "--non-rechargeable",
        action="store_true",
        help="Set if battery is primary / non-rechargeable.",
    )
    parser.add_argument(
        "--list-categories",
        action="store_true",
        help="Print all categories from data/battery-passport-2027-schema.json.",
    )
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args()

    schema = load_schema()
    if args.list_categories or not args.category:
        if args.json:
            print(json.dumps(schema, ensure_ascii=False, indent=2))
            return
        print(f"Regulation: {schema['regulation']} | Mandatory Date: {schema['mandatory_passport_date']}")
        print("-" * 72)
        for c in schema.get("categories", []):
            flag = "REQUIRED" if c["passport_required"] else "EXEMPT (EPR still applies)"
            print(f"- {c['category']:<20} | {flag:<26} | {c['threshold']}")
        print(f"\nGuide: {schema['source_url']}")
        print(f"Web Checker: {schema['interactive_checker']}")
        return

    res = evaluate(args.category, args.kwh, not args.non_rechargeable)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    status = "MANDATORY (Feb 18, 2027)" if res["battery_passport_required"] else "NOT REQUIRED (Battery EPR + CE Still Apply)"
    print(f"Category : {res['matched_category']} ({res['capacity_kwh']:.3f} kWh)")
    print(f"Passport : {status}")
    print(f"EPR      : Mandatory per EU destination country")
    print(f"Notes    : {res['reason']}")
    print(f"Web Tool : {res['interactive_checker']}")


if __name__ == "__main__":
    main()
