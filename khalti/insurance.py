from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "AndroidDevice"
options.automation_name = "UiAutomator2"

options.app_package = "com.khalti.qa"
options.app_activity = "com.khalti.MainActivity"

options.no_reset = True
options.ignore_hidden_api_policy_error = True

driver = webdriver.Remote("http://127.0.0.1:4723/wd/hub", options=options)

driver.implicitly_wait(10)


def scroll_until_bazaar():

    for _ in range(8):

        source = driver.page_source

        if "Bazaar" in source or "Bazaar Services" in source:
            print("Bazaar Services section found")
            return True

        # scroll down
        driver.swipe(500, 1600, 500, 900, 600)
        time.sleep(2)

    return False


# scroll until Bazaar Services
found = scroll_until_bazaar()

if found:
    try:
        insurance = driver.find_element(
            AppiumBy.XPATH,
            "//*[contains(@text,'Insurance')]"
        )
        insurance.click()
        print("Insurance clicked")

    except:
        print("Insurance not found, tapping fallback coordinate")
        driver.tap([(730,1050)])

else:
    print("Bazaar Services not detected")

input("Press Enter to close...")

driver.quit()
