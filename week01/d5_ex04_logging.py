import logging
from pathlib import Path
from utils import parse_qty,group_sales 

log_dir = Path(__file__).parent / "run_logs"
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | [%(levelname)s] | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler(log_dir / "qty_check.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log= logging.getLogger(__name__)

log.info("Run started")
samples = ["3", " 7 ", "two", "", "4.5", "-2", "0"]
accepted = 0
rejected = 0
for s in samples:
    try:
        result = parse_qty(s)
        log.info("accepted: %r -> %d", s, result)
        accepted += 1
        #print(f"{s!r} -> {result}")
    except ValueError as e:
        log.info("rejected: %r -> %s", s, e)
        rejected += 1
       # print(f"{s!r} -> Rejected: {e}")

log.info("%d accepted, %d rejected", accepted, rejected)
log.info("Run finished")

# log.info("Run started")
# log.warning("Something looks wrong")
# log.error("Something failed")