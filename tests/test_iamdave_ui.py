import pytest
from pages.home_page import HomePage


def test_homepage_loads_successfully(driver):
    home = HomePage(driver)
    home.load()

    assert "dave" in home.get_title().lower()


def test_homepage_body_is_visible(driver):
    home = HomePage(driver)
    home.load()

    assert home.is_homepage_loaded(), "Homepage body not visible"


# def test_navigation_click(driver):
#     home = HomePage(driver)
#     home.load()

#     clicked = home.click_first_valid_link()
#     assert clicked, "No clickable link found on page"


def test_input_field_interaction(driver):
    home = HomePage(driver)
    home.load()

    value = home.enter_text_in_visible_input("Automation Test")

    if value:
        assert value == "Automation Test"
    else:
        pytest.skip("No visible and enabled input field found")
