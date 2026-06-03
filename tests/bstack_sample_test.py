import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By


class BstackSampleTest(unittest.TestCase):
    def setUp(self):
        # The BrowserStack SDK patches webdriver.Remote and injects the platform
        # capabilities + credentials from browserstack.yml at runtime.
        self.driver = webdriver.Remote(
            command_executor="https://hub.browserstack.com/wd/hub",
            options=webdriver.ChromeOptions(),
        )

    def tearDown(self):
        self.driver.quit()

    def test_example(self):
        self.driver.get('https://bstackdemo.com/')

        # locating product on webpage and getting name of the product
        product_text = self.driver.find_element(By.XPATH, '//*[@id="1"]/p').text

        # clicking the 'Add to cart' button
        self.driver.find_element(By.XPATH, '//*[@id="1"]/div[4]').click()

        # waiting until the Cart pane has been displayed on the webpage
        self.driver.find_element(By.CLASS_NAME, 'float-cart__content')

        # locating product in cart and getting name of the product in cart
        product_cart_text = self.driver.find_element(
            By.XPATH,
            '//*[@id="__next"]/div/div/div[2]/div[2]/div[2]/div/div[3]/p[1]',
        ).text

        # checking whether product has been added to cart by comparing product name
        self.assertEqual(product_cart_text, product_text)


if __name__ == '__main__':
    unittest.main()
