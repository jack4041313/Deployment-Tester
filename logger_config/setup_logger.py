import logging
import datetime

execute_time = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def init_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        handlers=[
            logging.FileHandler(f"logger_config/execute_log_{execute_time}.txt", mode="w", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

    logging.getLogger("paramiko").setLevel(logging.WARNING)