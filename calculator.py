#!/usr/bin/env python3
"""Simple freelancer take-home pay calculator."""
import argparse

def calculate(gross: float, fee: float = 0.0, tax: float = 0.0, fixed: float = 0.0):
    after_fee = gross * (1 - fee)
    tax_amount = after_fee * tax
    net = after_fee - tax_amount - fixed
    return {
        "gross": gross,
        "after_fee": round(after_fee, 2),
        "tax": round(tax_amount, 2),
        "fixed": fixed,
        "net": round(net, 2)
    }

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--gross", type=float, required=True)
    p.add_argument("--fee", type=float, default=0.0)
    p.add_argument("--tax", type=float, default=0.0)
    p.add_argument("--fixed", type=float, default=0.0)
    args = p.parse_args()
    result = calculate(args.gross, args.fee, args.tax, args.fixed)
    for k, v in result.items():
        print(f"{k}: {v}")
