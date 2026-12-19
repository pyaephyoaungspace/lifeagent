import logging


def configure_logging() -> None:
    # HTTP request logs can contain private conversation details.
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
