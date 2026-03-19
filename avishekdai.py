from appium.webdriver.common.appiumby import AppiumBy
from selenium.common import TimeoutException, ElementNotVisibleException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .driverLoad import closeDriver
from .exportUtils import setup_log, save_screenshot
from .pinValidation import enter_mpin, otp_validation
from .configReader import readConfig
import pdb

logger = setup_log("logs/loginFxn.log")
config_props = "Config/config.properties"

def login(driver, username, password):
    try:
        # Tap GET STARTED
        login_btn = WebDriverWait(driver, 15, poll_frequency=0.3, ignored_exceptions=[ElementNotVisibleException,NoSuchElementException]).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "GET STARTED"))
        )
        login_btn.click()
        logger.info("Login button clicked successfully")

    except Exception as e:
        logger.error(f"GET STARTED button not found: {str(e)}")
        return "fail"

    # Handle permission popup if present
    try:
        perm = WebDriverWait(driver, 5, poll_frequency=0.1, ignored_exceptions=[ElementNotVisibleException,NoSuchElementException]).until(
            EC.presence_of_element_located((AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_button"))
        )
        perm.click()
        logger.info("Permission allowed")
    except TimeoutException:
        logger.info("Permission not needed")

    # Enter mobile number
    mobile_no = WebDriverWait(driver, 5, poll_frequency=0.1, ignored_exceptions=[ElementNotVisibleException,NoSuchElementException]).until(
        EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.EditText[@hint='Mobile Number']"))
    )
    mobile_no.click()
    mobile_no.send_keys(username)

    try:
        proceed_btn = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "PROCEED")
        if not proceed_btn.is_enabled():
            logger.warning("PROCEED button disabled → invalid or empty username")
            return "fail"
        proceed_btn.click()
    except Exception:
        logger.warning("PROCEED button not clickable → invalid username")
        return "fail"

    # ✅ Check for error after mobile number submission
    try:
        error_element = WebDriverWait(driver, 2, poll_frequency=0.3, ignored_exceptions=[ElementNotVisibleException,NoSuchElementException]).until(
            EC.presence_of_element_located((
                AppiumBy.XPATH,
                "//android.view.View[contains(@content-desc, 'Incorrect') or contains(@content-desc, 'required')]"
            ))
        )
        msg = error_element.get_attribute("content-desc")
        logger.warning(f"Mobile number validation failed: {msg}")
        return "fail"
    except TimeoutException:
        logger.info("Mobile number accepted, proceeding to password")

    # Enter password
    pwd_field = driver.find_element(AppiumBy.XPATH, "//android.widget.EditText[@hint='Password']")
    pwd_field.click()
    pwd_field.send_keys(password)
    driver.find_element(AppiumBy.XPATH, "//android.widget.Button[@content-desc='PROCEED']").click()

    # ✅ Final login error check
    try:
        error_element = WebDriverWait(driver, 5, poll_frequency=0.3, ignored_exceptions=[ElementNotVisibleException,NoSuchElementException]).until(
            EC.presence_of_element_located((
                AppiumBy.XPATH,
                "//android.view.View[contains(@content-desc, 'Incorrect') or contains(@content-desc, 'Login Failed') or contains(@content-desc, 'required')]"
            ))
        )
        msg = error_element.get_attribute("content-desc")
        logger.warning(f"Login failed: {msg}")
        return "fail"
    except TimeoutException:
        logger.info("User logged in successfully")
        return "success"