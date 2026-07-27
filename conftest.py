import pytest

from utils.driver_factory import (
    create_driver
)

from pages.home_page import (
    HomePage
)


@pytest.fixture
def driver():

    driver = create_driver()

    yield driver

    driver.quit()


@pytest.fixture
def home(driver):

    page = HomePage(driver)

    page.open_homepage()

    return page


Akaash has a good understanding of automation skills and explains different automation frameworks well. However, he should refresh his functional testing knowledge and gain a better understanding of testing processes to further strengthen his expertise.
