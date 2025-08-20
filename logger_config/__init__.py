import os
import time

current_time = time.strftime('%Y%m%dT%H%M%S', time.localtime(time.time() - 28800))
local_log_dir = "Test_log/ue_count"
remote_log_dir = f"/home/sysadmin/@storage/{current_time}_Deployment_Test_log"


def remote_ue_count_file_path(epoch):
    time_stamp = time.strftime('%Y%m%dT%H%M%S', time.localtime(time.time() - 28800))
    folder = f"{remote_log_dir}"
    path = f"{folder}/{time_stamp}_{epoch}.txt"
    return path


def local_ue_count_file_path(epoch):
    time_stamp = time.strftime('%Y%m%dT%H%M%S', time.localtime(time.time() - 28800))
    folder = f"{local_log_dir}"
    os.makedirs(folder, exist_ok=True)
    path = f"{folder}/{time_stamp}_{epoch}.txt"
    return path
