from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.device_name = "AndroidDevice"
options.app_package = "com.facebook.katana"
options.app_activity = "com.facebook.katana.LoginActivity"
options.automation_name = "UiAutomator2"

# FIX
options.ignore_hidden_api_policy_error = True

driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723/wd/hub",
    options=options
)

time.sleep(10)

driver.quit()




#this is test01 commit on test branch



#this is test02 commit on test branch will be shown in jira task

#this is test03 commit on test branch will be shown in jira task