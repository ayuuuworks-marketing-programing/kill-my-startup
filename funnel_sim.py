#!/usr/bin/env python3
"""
Deterministic + Monte Carlo GTM Funnel Simulator for kill-my-startup.
Zero external dependencies (Python 3 standard library only).
"""

import argparse
import json
import os
import random
import statistics


def load_benchmarks():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    bench_path = os.path.join(script_dir, "..", "references", "benchmarks.json")
    with open(bench_path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_simulation(budget, price, market, channel, persona_ctr, persona_cvr, runs=500):
    benchmarks = load_benchmarks()
    if market not in benchmarks:
        raise ValueError(f"Unknown market '{market}'. Choose from: {list(benchmarks.keys())}")
    if channel not in benchmarks[market]:
        raise ValueError(f"Unknown channel '{channel}'. Choose from: {list(benchmarks[market].keys())}")

    b = benchmarks[market][channel]
    cpm = b["cpm"]

    # Blend real-world channel baselines (70%) with synthetic persona signal (30%)
    # Cap rates to prevent unrealistic LLM optimism
    blended_ctr = min(0.15, (b["base_ctr"] * 0.70) + (persona_ctr * 0.30 * 0.10))
    blended_cvr = min(0.12, (b["base_cvr"] * 0.70) + (persona_cvr * 0.30 * 0.15))

    impressions_list, clicks_list, sales_list, rev_list = [], [], [], []

    random.seed(42)
    for _ in range(runs):
        # Add realistic market variance
        sim_cpm = max(1.0, cpm * random.uniform(0.85, 1.25))
        sim_ctr = max(0.001, blended_ctr * random.uniform(0.75, 1.25))
        sim_cvr = max(0.001, blended_cvr * random.uniform(0.70, 1.30))

        impressions = int((budget / sim_cpm) * 1000)
        clicks = int(impressions * sim_ctr)
        sales = int(clicks * sim_cvr)
        revenue = sales * price

        impressions_list.append(impressions)
        clicks_list.append(clicks)
        sales_list.append(sales)
        rev_list.append(revenue)

    med_imp = int(statistics.median(impressions_list))
    med_clicks = int(statistics.median(clicks_list))
    med_sales = int(statistics.median(sales_list))
    med_rev = round(statistics.median(rev_list), 2)

    cac = round(budget / med_sales, 2) if med_sales > 0 else float("inf")
    roas = round(med_rev / budget, 2) if budget > 0 else 0.0
    net_profit = round(med_rev - budget, 2)

    if roas >= 2.0 and cac < (price * 0.5):
        verdict = "GO"
    elif med_clicks >= 20 and roas >= 0.7:
        verdict = "PIVOT"
    else:
        verdict = "KILL"

    return {
        "verdict": verdict,
        "market": market,
        "channel": channel,
        "unit": b["unit"],
        "budget": budget,
        "price": price,
        "impressions": med_imp,
        "clicks": med_clicks,
        "sales": med_sales,
        "revenue": med_rev,
        "cac": cac,
        "roas": roas,
        "net_profit": net_profit,
        "effective_ctr_pct": round(blended_ctr * 100, 2),
        "effective_cvr_pct": round(blended_cvr * 100, 2),
    }


def main():
    parser = argparse.ArgumentParser(description="Run a GTM Funnel Simulation.")
    parser.add_argument("--budget", type=float, required=True)
    parser.add_argument("--price", type=float, required=True)
    parser.add_argument("--currency", type=str, default="$")
    parser.add_argument("--market", type=str, required=True)
    parser.add_argument("--channel", type=str, required=True)
    parser.add_argument("--persona-ctr", type=float, required=True, help="0.0 to 1.0")
    parser.add_argument("--persona-cvr", type=float, required=True, help="0.0 to 1.0")
    args = parser.parse_args()

    res = run_simulation(
        args.budget, args.price, args.market, args.channel, args.persona_ctr, args.persona_cvr
    )
    c = args.currency
    cac_str = f"{c}{res['cac']:,.2f}" if res["cac"] != float("inf") else "∞ (0 sales)"

    print(f"\n### Simulated Funnel ({res['market']} | {res['channel']})\n")
    print("| Metric | Simulated Result |")
    print("| :--- | :--- |")
    print(f"| **Verdict** | **{res['verdict']}** |")
    print(f"| **Marketing Budget** | {c}{res['budget']:,.2f} |")
    print(f"| **Est. Reach ({res['unit']})** | {res['impressions']:,} |")
    print(f"| **Est. Clicks / Replies** | {res['clicks']:,} ({res['effective_ctr_pct']}% CTR) |")
    print(f"| **Est. Conversions (Sales)** | {res['sales']:,} ({res['effective_cvr_pct']}% CVR) |")
    print(f"| **Simulated Revenue** | {c}{res['revenue']:,.2f} |")
    print(f"| **Customer Acquisition Cost (CAC)** | {cac_str} |")
    print(f"| **Return on Ad Spend (ROAS)** | {res['roas']}x |")
    print(f"| **Net Profit / Loss** | {c}{res['net_profit']:,.2f} |")
    print("\n```json")
    print(json.dumps(res, indent=2))
    print("```")


if __name__ == "__main__":
    main()
