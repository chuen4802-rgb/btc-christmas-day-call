"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a tight, evidence-first Bitcoin outlook to /output/entry.txt.
Standard library only, no network, fully deterministic: the same
bytes on every run. All prices were checked against live public
sources on 7 December 2026, 12:45 CST (CoinGecko $47,339, Kraken
$47,498, 24h low about $43,500); see SOURCES.md.
"""

from pathlib import Path
import json

CALL = {
    "asset": "BTC/USD",
    "as_of": "2026-12-07T12:45:00+08:00",
    "price_now_usd": 47400,
    "price_24h_low_usd": 43500,
    "target_date": "2026-12-25",
    "point_call_usd": 49000,
    "range_low_usd": 44000,
    "range_high_usd": 54000,
    "confidence_in_range_pct": 55,
    "bear_case_pct": 25,
    "bull_case_pct": 20,
}

OUTLOOK = """Christmas Day Bitcoin Call: $49,000 -- a relief rally that runs out of road at $50,000

Where Bitcoin stands

Bitcoin trades at $47,400 on 7 December 2026 (CoinGecko $47,339; Kraken $47,498, checked 12:45 CST). That price is the middle of a violent round trip, not the start of a trend: BTC fell to about $43,500 in the last 24 hours, then snapped back roughly 7% in a single day. The low was a washout; the bounce is dip-buying and short-covering. Neither tells us where the next two weeks go -- but together they mark the range the market actually defends: buyers step in near $44,000, sellers step in near $50,000.

The drivers that matter into year-end

1. Liquidity, not sentiment. The two weeks to Christmas are the thinnest trading stretch of the year. Thin books amplify every move, so the question is not whether BTC swings -- it will -- but whether any flow is big enough to hold a level. Nothing in the last 24 hours shows one.
2. The $50,000 wall. Round numbers matter because orders cluster there, and $50,000 is where this rally meets year-end profit-taking. Without a fresh catalyst, rallies into it stall -- the market has just shown it can fall $4,000 in a day, and buyers know it.
3. ETF flows are the marginal buyer. Spot ETF flows decide whether the rebound becomes a grind higher or a lower high. Net inflows returning would fund a slow climb; continued outflows cap every rally at the wall above. This is the single number to watch, and it is the one this call is most exposed to.
4. The December FOMC meeting is the only scheduled macro event left in 2026. It sets the tone for January, but a single meeting does not change the supply-and-demand picture above.
5. What does not matter: "Santa rally" folklore, social-media price targets, and any single whale wallet. None of them has moved this market in the last 24 hours, and none of them sets the Christmas close.

The call

Bitcoin closes Christmas Day, 25 December 2026, at $49,000 -- inside a $44,000 to $54,000 range, with 55% confidence the close lands in that range.

Why: buyers defended $43,500-$44,000, so the floor holds unless a fresh shock hits; the rebound's momentum carries price toward $50,000, but thin holiday liquidity and year-end selling cap it there. $49,000 is the middle of that grind -- a modest 3-4% above today's price, not a breakout and not a collapse.

Bear case (about 25%): ETF flows stay negative into the holidays and the $44,000 floor gives way, putting the Christmas close back near $43,000.
Bull case (about 20%): a genuine inflow surprise breaks $50,000 and momentum carries BTC toward $54,000 -- possible, but it needs a buyer this market has not shown yet.

This is a judgment, not a guarantee: in thin holiday markets, one large flow either way moves the close by thousands. The range is honest about that; the point call is where the evidence points.
"""

OUTPUT_PATH = Path("/output/entry.txt")
CALL_PATH = Path("/output/call.json")


def main() -> None:
    text = OUTLOOK.strip() + "\n"
    if len(text) < 200:
        raise ValueError("outlook too short to judge")
    for needle in ("$47,400", "$49,000", "$44,000", "$54,000", "55%"):
        if needle not in text:
            raise ValueError(f"outlook is missing its anchor: {needle}")
    # The range must be centred on the point call, and the three
    # scenarios (in-range, bear, bull) must add up to 100%.
    if CALL["range_low_usd"] + CALL["range_high_usd"] != 2 * CALL["point_call_usd"]:
        raise ValueError("range is not centred on the point call")
    if (
        CALL["confidence_in_range_pct"]
        + CALL["bear_case_pct"]
        + CALL["bull_case_pct"]
        != 100
    ):
        raise ValueError("scenario probabilities do not add up to 100")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    CALL_PATH.write_text(
        json.dumps(CALL, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
