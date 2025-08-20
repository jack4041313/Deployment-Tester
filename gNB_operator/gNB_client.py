import re
import os
import time
import logging
import logger_config

from gNB_operator.base_server import base_server

logger = logging.getLogger(__name__)


class gNB_client(base_server):
    def __init__(self, ip_address, username, password, port=22):
        super().__init__(ip_address, username, password, port)
        self.except_ue_count = None
        self.test_time = None
        self.epoch = None
        self.remote_file = None
        self.local_file = None

    def analysis_ue_recovery(self, except_ue, epoch):
        self.except_ue_count = except_ue
        self.epoch = epoch

        fail_count = 0
        result = "FAIL"
        ue_recover_time = "/"
        while fail_count < 10 and result != "PASS":
            logger.info(f"Check gNB UE count, Epoch={epoch}...")
            self.remote_file = logger_config.remote_ue_count_file_path(epoch=epoch)
            self.local_file = logger_config.local_ue_count_file_path(epoch=epoch)
            self._download_cu_log()
            result, ue_recover_time = self._pass_or_fail()

            if result == "PASS":
                break
            else:
                time.sleep(60)
                fail_count += 1

        return result, ue_recover_time

    def _create_dir_at_remote(self):
        sftp = self.ssh_client.open_sftp()
        try:
            # Test if remote_path exists
            sftp.chdir(logger_config.remote_log_dir)
        except IOError:
            # Create remote_path
            sftp.mkdir(logger_config.remote_log_dir)

        sftp.close()

    def _download_cu_log(self):
        # create dir
        self._create_dir_at_remote()
        os.makedirs(logger_config.local_log_dir, exist_ok=True)

        # dump gnb-cu log
        self.ssh_session.send(
            f"kubectl logs --since=20s $(kubectl get pods -n pegatron  | grep pega-gnb | awk "
            f"\'NR==1{{print $1}}\') -c gnb-cu --timestamps -n pegatron >> "
            f"{self.remote_file}\n"
        )
        time.sleep(15)
        output_lines = self.ssh_session.recv(65535).decode('utf-8')

        if "gnb-cu is not valid for pod" in output_lines:
            self.ssh_session.send(
                f"kubectl logs --since=20s $(kubectl get pods -n pegatron  | grep pega-gnb | awk "
                f"\'NR==2{{print $1}}\') -c gnb-cu --timestamps -n pegatron >> "
                f"{self.remote_file}\n"
            )
            time.sleep(15)

        # download file from server
        sftp = self.ssh_client.open_sftp()
        sftp.get(self.remote_file, self.local_file)
        sftp.close()

    def _pass_or_fail(self):
        try:
            # 要搜尋的IP地址
            target_ip = "192.168.14"

            # 正規表示法條件設定
            escaped_target_ip = re.escape(target_ip)
            pattern_str = r'\b' + escaped_target_ip + r'\b'
            pattern = re.compile(pattern_str)

            max_ue_count = 0

            # read cu log
            with open(self.local_file, 'r') as file:
                file_content = file.read()

            # 文件處理 一行一行的檢查
            lines = file_content.split('\n')
            matching_lines = []
            start_count_flag = 0
            ue_count = 0
            for line in lines:
                if start_count_flag == 1 and not pattern.search(line):
                    if ue_count > max_ue_count:
                        max_ue_count = ue_count
                    ue_count = 0
                    start_count_flag = 0
                elif pattern.search(line):
                    start_count_flag = 1
                    ue_count = ue_count + 1
                    matching_lines.append(line.strip())

            if max_ue_count >= self.except_ue_count:
                result = "PASS"
                current_time = time.strftime('%Y%m%dT%H%M%S', time.localtime(time.time() - 28800))
            else:
                result = "FAIL"
                current_time = "/"
            logger.info(f"Current UE count: {max_ue_count}")

        except Exception as err:
            logger.error(f"Analysis_current_UE_count fail：{err}")
            return False

        return result, current_time


if __name__ == "__main__":
    client = gNB_client(ip_address="10.255.174.190", username="sysadmin", password="Li69nux*")
    client.connect()

    result, ue_recover_time = client.analysis_ue_recovery(
        except_ue=1,
        epoch=1
    )

    print(ue_recover_time)

    client.disconnect()
