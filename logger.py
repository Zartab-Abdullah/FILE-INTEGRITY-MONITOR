
import logging
import os


def setup_logger():
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("FIM")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:
        handler = logging.FileHandler(
            "logs/security_events.log",
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


def log_changes(changes):
    logger = setup_logger()

    for change_type, files in changes.items():
        for file_path in files:

            message = f"{change_type}: {file_path}"

            if change_type == "MODIFIED":
                logger.warning(message)

            elif change_type == "DELETED":
                logger.error(message)

            elif change_type == "NEW":
                logger.info(message)


if __name__ == "__main__":
    print("Logger module loaded successfully!")
