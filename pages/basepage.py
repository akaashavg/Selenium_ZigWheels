from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def find(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_elements(self, locator):

        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        self.js_click(element)

    def js_click(self, element):
        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    def scroll_to_element(self, element):

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )
