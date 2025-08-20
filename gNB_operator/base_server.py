import logging
import paramiko

from paramiko.ssh_exception import (NoValidConnectionsError, AuthenticationException, ChannelException, SSHException)

logger = logging.getLogger(__name__)


class base_server:
    def __init__(self, ip_address, username, password, port=22):
        self.ip_address = ip_address
        self.username = username
        self.password = password
        self.port = port

        self.ssh_client = None
        self.ssh_session = None
        self.channel = None

    def connect(self):
        try:
            logger.info(f"Connect to server {self.ip_address}...")
            self.ssh_client = paramiko.SSHClient()
            self.ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

            # 連接到SSH伺服器
            self.ssh_client.connect(
                self.ip_address, port=self.port, username=self.username, password=self.password
            )
            self.ssh_session = self.ssh_client.invoke_shell()

        except NoValidConnectionsError as e:
            logging.error("[ERROR] Connect failure, ensure SSH is enabled: ", e)
        except ChannelException as e:
            logging.error("[ERROR] Channel connection failure : ", e)
        except AuthenticationException as e:
            logging.error("[ERROR] Username & Password error: ", e)
        except SSHException as e:
            logging.error("[ERROR] SSH Session failure : ", e)

    def disconnect(self):
        logger.info(f"Disconnect server {self.ip_address}...")
        self.ssh_client.close()