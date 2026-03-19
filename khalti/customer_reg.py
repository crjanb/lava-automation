from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "AndroidDevice"   # emulator or real device
options.automation_name = "UiAutomator2"

# Khalti QA app
options.app_package = "com.khalti.qa"
# Let Appium auto-detect the launch activity (BEST PRACTICE)
# options.app_activity = ".ui.MainActivity"  # optional

options.no_reset = True   # keep logged-in state if any

driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723/wd/hub",
    options=options
)

# wait so you can see the app opened
time.sleep(10)

driver.quit()