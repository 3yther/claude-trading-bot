"""
Main bot orchestration loop.

Runs every 4 hours on candle close (UTC).
1. Fetch latest candles
2. Compute indicators
3. Call Claude for signal
4. Validate signal
5. Execute trade (paper or live)
6. Log decision
"""

import os
import logging
from datetime import datetime
from dotenv import load_dotenv

# Load environment
load_dotenv()

logger = logging.getLogger(__name__)
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))


def main():
    """Main bot loop."""
    logger.info("Bot starting...")
    # TODO: Implement main loop
    pass


if __name__ == "__main__":
    main()
