from selenium.webdriver.common.by import By


def test_electric_bikes(home, driver):

    home.scroll_to_bikes_section()

    home.click_electric_tab()

    bikes = home.get_electric_bikes()

    print("\n")
    print("TOTAL ELECTRIC BIKES :", len(bikes))

    for i in range(len(bikes)):

        home.click_electric_tab()

        bikes = home.get_electric_bikes()

        bike_name = bikes[i].get_attribute(
            "title"
        ).strip()

        print("\n")
        print("BIKE :", bike_name)

        home.js_click(bikes[i])

        battery_capacity = driver.find_element(
            By.XPATH,
            '//*[@id="seoContSpecs"]/div[1]/table/tbody/tr[3]/td[1]'
        ).text

        charging_time = driver.find_element(
            By.XPATH,
            '//*[@id="seoContSpecs"]/div[1]/table/tbody/tr[4]/td[1]'
        ).text

        print(
            "Battery Capacity Field :",
            battery_capacity
        )

        print(
            "Charging Time Field :",
            charging_time
        )

        test_status = (
            "Battery Capacity" in battery_capacity
            or
            "Charging Time" in charging_time
        )

        if test_status:
            print("ELECTRIC BIKE VERIFIED")
        else:
            print("NOT AN ELECTRIC BIKE")

        assert test_status

        driver.back()

        home.scroll_to_bikes_section()