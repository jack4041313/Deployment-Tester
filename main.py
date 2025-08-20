import logging

from process_engine import engine
from logger_config.setup_logger import init_logger


init_logger()
logger = logging.getLogger(__name__)


def main(semaphore_url, dm_version, test_count, gNB_ip, except_ue):
    tester = engine(semaphore_url=semaphore_url, dm_version=dm_version, gNB_ip=gNB_ip)

    for count in range(0, test_count):
        # deploy wind river
        # tester.deploy_windriver()
        # tester.wait_for_sec(wait_time=1200)

        # deploy BBU
        # tester.deploy_bbu()
        # tester.wait_for_sec(wait_time=1200)
        # tester.check_UE_status(except_ue=except_ue, epoch=count)

        # deploy OSS
        tester.deploy_oss()
        tester.wait_for_sec(wait_time=1200)

    del tester


if __name__ == "__main__":
    test_config = {
        "semaphore_url": "http://10.255.175.28:43000/",
        "dm_version": "DM_v25.8.0.S",
        "test_count": 2,
        "gNB_ip": "10.255.174.190",
        "except_ue": 1
    }

    main(
        semaphore_url=test_config["semaphore_url"],
        dm_version=test_config["dm_version"],
        test_count=test_config["test_count"],
        gNB_ip=test_config["gNB_ip"],
        except_ue=test_config["except_ue"]
    )
