from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class HomePage(BasePage):

    URL = "https://www.zigwheels.com/"
    NEW_BIKES_SECTION = (
        By.XPATH,
        '//*[@id="newBikes"]/div/div[1]/h2'
    )

    BODY_TYPE_SECTION = (
        By.ID,
        "newBikes2"
    )

# Mileage Test

    BEST_MILEAGE_TAB = (
        By.XPATH,
        '//*[@id="bike-tabs"]/li[1]'
    )

    BIKE_NAMES = (
        By.XPATH,
        '//*[@id="newBikes"]//a[@data-track-label="best-mileage-bike"]'
    )

    BIKE_MILEAGES = (
        By.XPATH,
        '//*[@id="newBikes"]//a[@data-track-label="best-mileage-bike"]/following-sibling::div[@class="par"]'
    )

# Popular Bikes

    POPULAR_TAB = (
        By.XPATH,
        '//*[@id="bike-tabs"]/li[2]'
    )

    POPULAR_BIKES = (
        By.XPATH,
        "//a[@data-track-label='popular-bikes-bike']"
    )

# Upcoming Bikes

    UPCOMING_TAB = (
        By.XPATH,
        '//*[@id="bike-tabs"]/li[4]'
    )

    UPCOMING_BIKES = (
        By.XPATH,
        "//a[@data-track-label='upcoming-bikes-bike']"
    )

    SLIDER_NEXT = (
        By.XPATH,
        '//*[@id="zw-cmnSilder"]/div/div/div[2]/span[2]'
    )

# Electric Bikes

    ELECTRIC_TAB = (
        By.ID,
        "electric-bikes"
    )

    ELECTRIC_BIKES = (
        By.XPATH,
        "//a[@data-track-label='electric-bike-bike']"
    )

# Body Type Tabs

    SPORTS_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[1]'
    )

    CRUISER_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[2]'
    )

    OFFROAD_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[3]'
    )

    COMMUTER_TAB = (
        By.XPATH,
        '//*[@id="newBikes2"]/div/div[1]/div/ul/li[4]'
    )

    SPORTS_BIKES = (
        By.XPATH,
        "//a[@data-track-label='best-sports-bike']"
    )

    CRUISER_BIKES = (
        By.XPATH,
        "//a[@data-track-label='best-cruiser-bike']"
    )

    OFFROAD_BIKES = (
        By.XPATH,
        "//a[@data-track-label='best-offroad-bike']"
    )

    COMMUTER_BIKES = (
        By.XPATH,
        "//a[@data-track-label='commuter-bike-bike']"
    )

# Common Methods

    def open_homepage(self):
        self.driver.get(self.URL)

    def scroll_to_bikes_section(self):

        section = self.find(
            self.NEW_BIKES_SECTION
        )

        self.scroll_to_element(section)

    def scroll_to_body_type_section(self):

        section = self.find(
            self.BODY_TYPE_SECTION
        )

        self.scroll_to_element(section)

    def click_tab(self, locator):

        tab = self.find(locator)

        self.js_click(tab)

# Mileage Methods

    def click_best_mileage(self):
        tab = self.find(
            self.BEST_MILEAGE_TAB
        )

        self.js_click(tab)

    def get_bike_names(self):

        bikes = self.get_elements(
            self.BIKE_NAMES
        )

        return [
            bike.text.strip()
            for bike in bikes
            if bike.text.strip()
        ]

    def get_bike_mileages(self):

        mileages = self.get_elements(
            self.BIKE_MILEAGES
        )

        return [
            mileage.text.strip()
            for mileage in mileages
            if mileage.text.strip()
        ]

# Popular Bike Methods

    def click_popular_tab(self):

        self.click_tab(
            self.POPULAR_TAB
        )

    def get_popular_bikes(self):

        bikes = self.get_elements(
            self.POPULAR_BIKES
        )

        return [
            bike
            for bike in bikes
            if bike.text.strip()
        ]

# Upcoming Bike Methods


    def click_upcoming_tab(self):

        self.click_tab(
            self.UPCOMING_TAB
        )

    def get_upcoming_bikes(self):

        return self.get_elements(
            self.UPCOMING_BIKES
        )

    def click_next_slider(self):

        next_btn = self.find(
            self.SLIDER_NEXT
        )

        self.js_click(next_btn)

# Electric Bike Methods

    def click_electric_tab(self):

        self.click_tab(
            self.ELECTRIC_TAB
        )

    def get_electric_bikes(self):

        return self.get_elements(
            self.ELECTRIC_BIKES
        )

# Sports Bike Methods

    def get_sports_bikes(self):

        return self.get_elements(
            self.SPORTS_BIKES
        )

# Cruiser Bike Methods

    def get_cruiser_bikes(self):

        return self.get_elements(
            self.CRUISER_BIKES
        )

# Offroad Bike Methods

    def get_offroad_bikes(self):

        return self.get_elements(
            self.OFFROAD_BIKES
        )

# Commuter Bike Methods

    def get_commuter_bikes(self):

        return self.get_elements(
            self.COMMUTER_BIKES
        )