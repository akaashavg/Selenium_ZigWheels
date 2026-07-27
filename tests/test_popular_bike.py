from selenium.webdriver.common.by import By


def test_popular_bikes(home, driver):

    home.scroll_to_bikes_section()

    home.click_popular_tab()

    bikes = home.get_popular_bikes()

    print("\n")
    print("TOTAL POPULAR BIKES :", len(bikes))
    total_bikes = len(bikes)

    for i in range(total_bikes):

        home.scroll_to_bikes_section()

        home.click_popular_tab()

        bikes = home.get_popular_bikes()

        bike_name = bikes[i].text.strip()

        if not bike_name:
            continue

        print("\n")
        print("BIKE :", bike_name)

        home.js_click(bikes[i])

        rating = driver.find_element(
            By.XPATH,
            "//span[@class='ur-ncr']//span"
        ).text

        reviews = driver.find_element(
            By.XPATH,
            "//div[@class='d-b pull-left']//span[2]"
        ).text

        rating_value = float(
            rating.split("/")[0]
        )

        review_count = int(
            ''.join(
                filter(str.isdigit, reviews)
            )
        )

        print("Rating :", rating_value)
        print("Reviews :", review_count)

        test_status = (
            rating_value > 4
            or
            review_count > 2000
        )

        if test_status:
            print("PASSED")
        else:
            print("FAILED")

        assert test_status

        driver.back()

        home.scroll_to_bikes_section()