from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()

    page = context.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration', wait_until='networkidle')

    email_input = page.get_by_test_id('registration-form-email-input').locator('input')
    email_input.focus()

    for character in 'user.name@gmail.com':
        page.keyboard.type(character, delay = 30)

    username_input = page.get_by_test_id('registration-form-username-input').locator('input')
    username_input.focus()

    for character in 'username':
        page.keyboard.type(character, delay= 30)

    password_input = page.get_by_test_id('registration-form-password-input').locator('input')
    password_input.focus()

    for character in 'password':
        page.keyboard.type(character, delay = 30)

    registration_button = page.get_by_test_id('registration-page-registration-button')
    expect(registration_button).to_be_enabled()
    registration_button.click()

    context.storage_state(path='browser-state.json')

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state='browser-state.json')

    page = context.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses', wait_until='networkidle')

    courses_header = page.get_by_test_id('courses-list-toolbar-title-text')
    expect(courses_header).to_be_visible()
    expect(courses_header).to_have_text('Courses')

    courses_header__icon = page.get_by_test_id('courses-list-empty-view-icon').locator('path')
    expect(courses_header__icon).to_be_visible()

    courses_header__title = page.get_by_test_id('courses-list-empty-view-title-text')
    expect(courses_header__title).to_be_visible()
    expect(courses_header__title).to_have_text('There is no results')

    courses_header__description = page.get_by_test_id('courses-list-empty-view-description-text')
    expect(courses_header__description).to_be_visible()
    expect(courses_header__description).to_have_text('Results from the load test pipeline will be displayed here')