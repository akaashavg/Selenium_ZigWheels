def test_best_mileage(home):

    home.scroll_to_bikes_section()

    home.click_best_mileage()

    bike_names = home.get_bike_names()
    bike_mileages = home.get_bike_mileages()

    print("\n")
    print("TOTAL BIKES FOUND :", len(bike_names))

    test_status = True

    for name, mileage in zip(
            bike_names,
            bike_mileages):

        mileage_value = int(
            ''.join(
                filter(str.isdigit, mileage)
            )
        )

        print(f"{name} --> {mileage}")

        if mileage_value <= 65:
            test_status = False

    print("\n")

    if test_status:
        print("TEST CASE PASSED")
    else:
        print("TEST CASE FAILED")

    assert test_status