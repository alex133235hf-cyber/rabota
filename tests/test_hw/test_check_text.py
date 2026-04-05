from pages.demoqa import DemoQA

def test_check_footer_text(browser):
    page = DemoQA(browser)
    page.visit()

    expected_text = '© 2013-2020 TOOLSQA.COM | ALL RIGHTS RESERVED.'
    assert page.footer.get_text() == expected_text

def test_check_center_text(browser):
    page = DemoQA(browser)
    page.visit()

    page.elements_button.click()

    expected_text = 'Please select an item from left to start practice.'
    assert expected_text in page.practice_text.get_text()