import argparse
import json

from .config import get_settings
from .services.ingestion import HFDailyIngestionService


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Hugging Face daily paper ingestion")
    parser.add_argument("--date", required=True, help="Target date in YYYY-MM-DD format")
    parser.add_argument("--max-papers", type=int, default=None, help="Optional limit for test runs")
    args = parser.parse_args()

    service = HFDailyIngestionService(settings=get_settings())
    result = service.ingest_date(date_str=args.date, max_papers=args.max_papers)
    print(json.dumps(result.model_dump(mode="json"), indent=2))


if __name__ == "__main__":
    main()
