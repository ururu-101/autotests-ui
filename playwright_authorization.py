from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    # browser = playwright.webkit.launch(headless=False)

    page = browser.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login')
    page.wait_for_timeout(500)
    # email_input= page.locator('//div[@data-testid="login-form-email-input"]//div//input')
    email_input= page.get_by_test_id('login-form-email-input').locator('//input')
    email_input.fill('user.name@gmail.com')
    page.wait_for_timeout(500)

    # password_input = page.locator('//div[@data-testid="login-form-password-input"]//div//input')
    password_input = page.get_by_test_id('login-form-password-input').locator('//input')
    password_input.fill('password')
    
    page.wait_for_timeout(500)
    # login_btn = page.locator('//button[@id="login-page-login-button"]')
    login_btn = page.get_by_test_id('login-page-login-button')
    login_btn.click()

    page.wait_for_timeout(500)
    # alert_message = page.locator('//div[@data-testid="login-page-wrong-email-or-password-alert"]')
    alert_message = page.get_by_test_id('login-page-wrong-email-or-password-alert')

    expect(alert_message).to_be_visible()
    expect(alert_message).to_have_text('Wrong email or password')

    page.wait_for_timeout(500)
    print('Done')
