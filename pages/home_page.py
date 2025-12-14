from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    URL = "https://www.iamdave.ai"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # More stable locators
    BODY = (By.TAG_NAME, "body")
    ALL_LINKS = (By.TAG_NAME, "a")
    ALL_INPUTS = (By.TAG_NAME, "input")

    def load(self):
        self.driver.get(self.URL)

    def get_title(self):
        return self.driver.title

    def is_homepage_loaded(self):
        """Verify page loaded by checking body visibility"""
        body = self.wait.until(EC.visibility_of_element_located(self.BODY))
        return body.is_displayed()

    def click_first_valid_link(self):
        links = self.driver.find_elements(*self.ALL_LINKS)
        for link in links:
            try:
                if link.is_displayed() and link.is_enabled():
                    link.click()
                    return True
            except:
                continue
        return False

    def enter_text_in_visible_input(self, text):
        inputs = self.driver.find_elements(*self.ALL_INPUTS)
        for field in inputs:
            if field.is_displayed() and field.is_enabled():
                field.send_keys(text)
                return field.get_attribute("value")
        return None
