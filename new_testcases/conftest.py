import pytest
from selenium.webdriver import Chrome,ChromeOptions,Firefox,Edge
o = ChromeOptions()
o.add_experimental_option("detach", True)
'''
@pytest.fixture(params=['chrome', 'firefox', 'edge'])
def launch(request):
    if request.param == 'chrome':
        driver = Chrome(o)
    elif request.param == 'firefox':
        driver = Firefox()
    elif request.param == 'Edge':
        driver = Edge()
    driver.get("https://www.myntra.com/")
    driver.implicitly_wait(2)
    yield driver
    driver.quit()
'''

@pytest.fixture
def launch():
    driver = Chrome(o)
    driver.get("https://www.myntra.com/")
    driver.implicitly_wait(2)
    yield driver
    driver.quit()

