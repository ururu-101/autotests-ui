import pytest
from playwright.sync_api import expect, Page

from pages.registration_page import RegistrationPage

from pages.dashboard_page import DashboardPage


@pytest.mark.registration
@pytest.mark.regression
def test_successful_registration(
    registration_page: RegistrationPage, dashboard_page: DashboardPage
):
    registration_page.visit(
        "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration"
    )
    registration_page.fill_registration_form(
        "user.name@gmail.com", "username", "password"
    )

    registration_page.click_registration_button()

    dashboard_page.check_dashboard_title()

    # dashboard_page.check_dashboard_title()
    # page.wait_for_timeout(4000)
    # dashboard_page.visit(
    #     "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/dashboard"
    # )
    # dashboard_page.check_dashboard_title()
    # chromium_page.goto(
    #     "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration"
    # )

    # email_input = chromium_page.get_by_test_id("registration-form-email-input").locator(
    #     "input"
    # )
    # expect(email_input).to_be_visible()
    # email_input.fill("user.name@gmail.com")

    # username_input = chromium_page.get_by_test_id(
    #     "registration-form-username-input"
    # ).locator("input")
    # expect(username_input).to_be_visible()
    # username_input.fill("username")

    # password_input = chromium_page.get_by_test_id(
    #     "registration-form-password-input"
    # ).locator("input")
    # expect(password_input).to_be_visible()
    # password_input.fill("password")

    # registration_button = chromium_page.get_by_test_id(
    #     "registration-page-registration-button"
    # )
    # expect(registration_button).to_be_visible()
    # registration_button.click()

    # navigation = chromium_page.get_by_test_id("navigation-navbar-app-title-text")
    # expect(navigation).to_be_visible()

    # dashboard_title = chromium_page.get_by_test_id("dashboard-toolbar-title-text")
    # expect(dashboard_title).to_have_text("Dashboard")
