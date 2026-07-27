from selenium.webdriver.common.by import By


def test_upcoming_bikes(home, driver):

    home.scroll_to_bikes_section()

    home.click_upcoming_tab()

    bikes = home.get_upcoming_bikes()

    print("\n")
    print("VISIBLE UPCOMING BIKES :", len(bikes))

    for i in range(len(bikes)):

        home.click_upcoming_tab()

        bikes = home.get_upcoming_bikes()

        bike_name = bikes[i].get_attribute(
            "title"
        ).strip()

        print("\n")
        print("BIKE :", bike_name)

        home.js_click(bikes[i])

        launch_date = driver.find_element(
            By.XPATH,
            "//ul[@class='nm-upcoming txt-l']//li[2]//span[2]//span"
        ).text

        expected_launch = driver.find_element(
            By.XPATH,
            "//ul[@class='nm-upcoming txt-l']//li[2]//span[2]//span[3]"
        ).text

        print("Launch Date :", launch_date)
        print("Launch Text :", expected_launch)

        test_status = (
            launch_date.strip() != ""
            and
            "Expected" in expected_launch
        )

        if test_status:
            print("PASSED")
        else:
            print("FAILED")

        assert test_status

        driver.back()

        home.scroll_to_bikes_section()