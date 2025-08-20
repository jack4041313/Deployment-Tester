from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class dm_driver:
    def __init__(self, scale_factor=1):
        options = webdriver.ChromeOptions()
        options.add_argument(f"--force-device-scale-factor={scale_factor}")
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()

    def search_URL(self, url):
        self.driver.get(url)

    def enter_message_byID(self, ID, message):
        self._wait_until_id(ID=ID)
        frame = self.driver.find_element(By.ID, ID)
        frame.send_keys(message)

    def mouse_click_byClass(self, class_name):
        self._wait_until_class(class_name=class_name)
        button = self.driver.find_element(By.CLASS_NAME, class_name)
        button.click()

    def mouse_click_byXPATH(self, xpath):
        self._wait_until_xpath(xpath=xpath)
        button = self.driver.find_element(By.XPATH, xpath)
        button.click()

    def find_element_byClass_and_String(self, class_name, except_string):
        self._wait_until_class(class_name=class_name)
        elements = self.driver.find_elements(By.CLASS_NAME, class_name)

        for element in elements:
            if except_string in element.text:
                return element

    def _wait_until_id(self, ID):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.ID, ID)))

    def _wait_until_class(self, class_name):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, class_name)))

    def _wait_until_xpath(self, xpath):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))

    def close_driver(self):
        self.driver.close()