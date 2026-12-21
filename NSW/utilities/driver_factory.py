from selenium import webdriver
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


class DriverFactory:
    CHROME = 1
    FIREFOX = 2
    EDGE = 3

    @staticmethod
    def create_driver(driver_id: int, is_headless=False):
        if int(driver_id) == 1:
            chrome_options = Options()
            if is_headless:
                chrome_options.add_argument("--headless")
            driver = webdriver.Chrome(ChromeDriverManager().install(), options=chrome_options)
        elif int(driver_id) == 2:
            driver = webdriver.Firefox(executable_path=GeckoDriverManager().install())
        elif int(driver_id) == 3:
            driver = webdriver.Edge(EdgeChromiumDriverManager().install())
        else:
            driver = webdriver.Chrome(ChromeDriverManager().install())
        return driver


