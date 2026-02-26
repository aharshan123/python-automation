from time import sleep

class WelcomePage:

    def __init__(self, driver):
        self.driver = driver

    def search(self):
        self.driver.find_element("xpath", '//input[@class="desktop-searchBar"]').send_keys("shirts")
        sleep(2)