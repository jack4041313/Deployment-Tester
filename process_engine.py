import time
import logging

from gNB_operator.gNB_client import gNB_client
from web_operator.semaphore_client import semaphore_client

logger = logging.getLogger(__name__)


class engine:
    def __init__(self, semaphore_url, dm_version, gNB_ip):
        self.semaphore_url = semaphore_url
        self.dm_version = dm_version
        self.gNB_ip = gNB_ip
        self.deployer = None

    def deploy_bbu(self):
        self._login_semaphore()
        self.deployer.bbu_run()
        self._close_semaphore()

    def deploy_oss(self):
        self._login_semaphore()
        self.deployer.oss_run()
        self._close_semaphore()

    def _close_semaphore(self):
        self.deployer.close_web()

    def _login_semaphore(self):
        self.deployer = semaphore_client(url=self.semaphore_url)
        self.deployer.login()
        self.deployer.select_dm_version(version=self.dm_version)

    def wait_for_sec(self, wait_time):
        """
        Wait
        """
        for sec in range(0, wait_time):
            if sec % 300 == 0:
                logging.info("Wait {sec} seconds...".format(sec=wait_time - sec))
            time.sleep(1)

    def check_UE_status(self, except_ue, epoch):
        client = gNB_client(ip_address=self.gNB_ip, username="sysadmin", password="Li69nux*")
        client.connect()

        result, ue_recover_time = client.analysis_ue_recovery(
            except_ue=except_ue,
            epoch=epoch
        )

        client.disconnect()
        del client
