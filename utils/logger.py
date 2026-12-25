import logging
import os


def get_logger(name: str) -> logging.Logger:
    os.makedirs("logs", exist_ok=True)
    worker = os.getenv("PYTEST_XDIST_WORKER", "main")
    log_file = os.path.join("logs", f"run_{worker}.log")

    logger = logging.getLogger(f"{name}.{worker}")
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)

        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)
        logger.propagate = False

    return logger
