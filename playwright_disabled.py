from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login', wait_until='networkidle')

    login_button = page.get_by_test_id('login-page-login-button')
    expect(login_button).to_be_disabled()

    # email_input = page.get_by_test_id('login-form-email-input').locator('input')
    # email_input.focus()

    # for char in 'user.name@gmail.com':
    #     page.keyboard.type(char, delay=100)

    # page.keyboard.press('ControlOrMeta+A')

    # page.evaluate('''
    #     const title = document.getElementById('authentication-ui-course-title-text');
    #     title.textContent = 'Course';
    # ''')




    # password_input = page.get_by_test_id('login-form-password-input').locator('input')
    # password_input.focus();
    # password_input.fill('password')

    # for char in 'password':
        # page.keyboard.type(char, delay=200)

    
    # login_button.click()



    page.wait_for_timeout(2000)
    print('Hello')