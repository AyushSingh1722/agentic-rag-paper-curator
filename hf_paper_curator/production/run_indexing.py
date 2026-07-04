import argparse
import json

from .config import get_settings
from .services.indexing import HFDailyIndexingService, OpenSearchHFIndexBackend


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Hugging Face daily paper indexing")
    parser.add_argument("--date", required=True, help="Target date in YYYY-MM-DD format")
    args = parser.parse_args()

    settings = get_settings()
    backend = OpenSearchHFIndexBackend(settings=settings)
    service = HFDailyIndexingService(settings=settings, index_backend=backend)
    result = service.index_date(date_str=args.date)
    print(json.dumps(result.model_dump(mode="json"), indent=2))


if __name__ == "__main__":
    main()
