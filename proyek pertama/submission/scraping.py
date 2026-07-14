from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from google_play_scraper import Sort, reviews


APP_CANDIDATES = [
    ("com.gojek.app", "Gojek"),
    ("com.shopee.id", "Shopee"),
    ("com.tokopedia.tkpd", "Tokopedia"),
    ("id.dana", "DANA"),
    ("ovo.id", "OVO"),
    ("com.traveloka.android", "Traveloka"),
]


def scrape_reviews(app_id: str, target_count: int, batch_size: int = 200) -> pd.DataFrame:
    rows: list[dict] = []
    token = None

    while len(rows) < target_count:
        batch, token = reviews(
            app_id,
            lang="id",
            country="id",
            sort=Sort.NEWEST,
            count=min(batch_size, target_count - len(rows)),
            continuation_token=token,
        )
        rows.extend(batch)
        if token is None or not batch:
            break

    df = pd.DataFrame(rows)
    if df.empty:
        return pd.DataFrame(columns=["review", "score", "date", "userName"])

    df = df.rename(columns={"content": "review", "at": "date"})
    keep_columns = ["review", "score", "date", "userName"]
    return df[keep_columns].drop_duplicates(subset=["review", "userName", "date"])


def scrape_with_fallback(target_count: int) -> tuple[pd.DataFrame, str, str]:
    last_error: Exception | None = None
    for app_id, app_name in APP_CANDIDATES:
        try:
            df = scrape_reviews(app_id, target_count)
            if len(df) >= min(1000, target_count):
                return df, app_id, app_name
        except Exception as exc:
            last_error = exc
    raise RuntimeError(f"Scraping failed for all candidate apps. Last error: {last_error}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape Google Play reviews for sentiment analysis.")
    parser.add_argument("--target", type=int, default=10000, help="Number of reviews to scrape.")
    parser.add_argument("--output", type=Path, default=Path("dataset.csv"), help="Output CSV path.")
    args = parser.parse_args()

    df, app_id, app_name = scrape_with_fallback(args.target)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.output, index=False)
    print(f"Saved {len(df)} reviews from {app_name} ({app_id}) to {args.output}")


if __name__ == "__main__":
    main()
