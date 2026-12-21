from selenium.webdriver.common.action_chains import ActionChains


class ScrollingHelper():
    def __init__(self, driver):
        self.driver = driver
        self.actions = ActionChains(self.driver)
        self.timeout = 10

    def scroll_horizontally(self, x):
        self.driver.execute_script(f"window.scrollBy({x},0)")

    def scroll_vertically(self, y):
        self.driver.execute_script(f"window.scrollTo(0,{y})")


