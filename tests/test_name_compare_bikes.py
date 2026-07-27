from selenium.webdriver.common.by import By


def validate_category(
        home,
        driver,
        category_name,
        tab_locator,
        get_bikes):

    print("\n")
    print(category_name)
    home.click_tab(tab_locator)

    bikes = get_bikes()

    print(
        "TOTAL BIKES FOUND :",
        len(bikes)
    )

    for i in range(len(bikes)):

        home.click_tab(tab_locator)

        bikes = get_bikes()

        card_name = bikes[i].get_attribute(
            "title"
        ).strip()

        print("\n")
        print("CARD NAME :", card_name)

        home.js_click(bikes[i])

        page_name = driver.find_element(
            By.XPATH,
            "/html/body/main/div[1]/div/div/div[2]/header/h1"
        ).text.strip()

        print("PAGE NAME :", page_name)

        card_words = set(
            card_name.lower().split()
        )

        page_words = set(
            page_name.lower().split()
        )

        test_status = (
            card_words == page_words
        )

        if test_status:
            print("PASSED")
        else:
            print("FAILED")

        assert test_status

        driver.back()

        home.scroll_to_body_type_section()


def test_body_type_bikes(home, driver):

    home.scroll_to_body_type_section()

    validate_category(
        home,
        driver,
        "SPORTS BIKES",
        home.SPORTS_TAB,
        home.get_sports_bikes
    )

    validate_category(
        home,
        driver,
        "CRUISER BIKES",
        home.CRUISER_TAB,
        home.get_cruiser_bikes
    )

    validate_category(
        home,
        driver,
        "OFF ROAD BIKES",
        home.OFFROAD_TAB,
        home.get_offroad_bikes
    )

    validate_category(
        home,
        driver,
        "COMMUTER BIKES",
        home.COMMUTER_TAB,
        home.get_commuter_bikes
    )