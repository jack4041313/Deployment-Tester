import logging
import time

from web_operator.dm_driver import dm_driver

logger = logging.getLogger(__name__)


class semaphore_client:
    def __init__(self, url):
        self.url = url
        self.driver = dm_driver()

    def login(self):
        # search Semaphore URL
        logger.info(f"search URL: {self.url}")
        self.driver.search_URL(url=self.url)

        # enter username adb password
        username = "admin"
        password = "Aut0m@tion-eFFecT"
        logger.info(f"username: {username}")
        self.driver.enter_message_byID(ID="input-20", message=username)
        logger.info(f"password: {password}")
        self.driver.enter_message_byID(ID="input-23", message=password)

        # click login button
        logger.info(f"click login button")
        self.driver.mouse_click_byClass(
            class_name="v-btn.v-btn--block.v-btn--is-elevated.v-btn--has-bg.theme--light.v-size--default.primary"
        )

    def select_dm_version(self, version):
        logger.info(f"select dm version")
        self.driver.mouse_click_byClass(class_name="v-icon.notranslate.mdi.mdi-chevron-down.theme--dark")

        logger.info(f"click version {version}")
        button = self.driver.find_element_byClass_and_String(class_name="v-list-item__content", except_string=version)
        button.click()
        time.sleep(3)

        logger.info(f"click 任務範本")
        button = self.driver.find_element_byClass_and_String(class_name="v-list-item__title", except_string="任務範本")
        button.click()
        time.sleep(3)

    def bbu_run(self):
        logger.info(f"click bbu run")
        self.driver.mouse_click_byXPATH(
            xpath="/html/body/div/div/main/div/div/div[5]/div/table/tbody/tr[4]/td[10]/button"
        )

        logger.info(f"click 運行")
        button = self.driver.find_element_byClass_and_String(class_name="v-btn__content", except_string="運行")
        button.click()
        time.sleep(5)

    def oss_run(self):
        logger.info(f"click oss run")
        self.driver.mouse_click_byXPATH(
            xpath="/html/body/div/div/main/div/div/div[5]/div/table/tbody/tr[6]/td[10]/button"
        )

        logger.info(f"click 運行")
        button = self.driver.find_element_byClass_and_String(class_name="v-btn__content", except_string="運行")
        button.click()
        time.sleep(5)

    def windriver_run(self):
        logger.info(f"click windriver run")
        self.driver.mouse_click_byXPATH(
            xpath="/html/body/div/div/main/div/div/div[5]/div/table/tbody/tr[1]/td[10]/button"
        )

        logger.info(f"click 運行")
        button = self.driver.find_element_byClass_and_String(class_name="v-btn__content", except_string="運行")
        button.click()
        time.sleep(5)

    def close_web(self):
        self.driver.close_driver()
