import unittest

from selenium import webdriver


class BstackLocalTest(unittest.TestCase):
    def setUp(self):
        # The BrowserStack SDK patches webdriver.Remote and injects the platform
        # capabilities + credentials from browserstack.yml at runtime. With
        # browserstackLocal: true the SDK also starts the BrowserStack Local tunnel.
        self.driver = webdriver.Remote(
            command_executor="https://hub.browserstack.com/wd/hub",
            options=webdriver.ChromeOptions(),
        )

    def tearDown(self):
        self.driver.quit()

    def test_local(self):
        self.driver.get('http://bs-local.com:45454')
        local_page_title = self.driver.title
        self.assertEqual(local_page_title, 'BrowserStack Local')


if __name__ == '__main__':
    unittest.main()
