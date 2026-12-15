from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration', wait_until='networkidle')

    registration_button = page.get_by_test_id('registration-page-registration-button')
    expect(registration_button).to_be_disabled()

    email_input = page.get_by_test_id('registration-form-email-input').locator('input')
    email_input.focus()

    for character in 'user.name@gmail.com':
        page.keyboard.type(character, delay=30)

    user_name = page.get_by_test_id('registration-form-username-input').locator('input')
    user_name.focus()

    for character in 'username':
        page.keyboard.type(character, delay=30)

    password_input = page.get_by_test_id('registration-form-password-input').locator('input')
    password_input.focus()

    for character in 'password':
        page.keyboard.type(character, delay= 30)

    expect(registration_button).to_be_enabled()
    registration_button.click()

    page.evaluate('''
    localStorage.setItem('key', 'value');
    ''')
    context.storage_state(path='browser_state.json')

    page.wait_for_timeout(1000)


from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state='browser_state.json')
    page = context.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/dashboard', wait_until='networkidle')

    page.wait_for_timeout(3000)