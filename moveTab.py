from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# [Setup Options Tetap Sama...]
options = UiAutomator2Options()
options.platform_name = 'Android'
options.automation_name = 'UiAutomator2'
options.device_name = 'VirtualDevice'
options.app_package = 'com.code2lead.kwad'
options.app_activity = 'com.code2lead.kwad.MainActivity'

driver = webdriver.Remote('http://127.0.0.1:4723', options=options)

try:
    # Buat objek wait dengan batas waktu maksimal 10 detik
    wait = WebDriverWait(driver, 10)

    # 1. Menunggu sampai tombol Tab BISA DIKLIK (clickable)
    btn_enter_value = wait.until(EC.element_to_be_clickable((AppiumBy.ID, 'com.code2lead.kwad:id/TabView')))
    btn_enter_value.click()
    
    btn_enter_value = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, '//android.support.v7.app.ActionBar.Tab[@content-desc="Sport"]')))
    btn_enter_value.click()

    btn_enter_value = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, '//android.support.v7.app.ActionBar.Tab[@content-desc="Movie"]')))
    btn_enter_value.click()
    
    # 3. Menunggu sampai tombol Kembali BISA DIKLIK
    btn_submit = wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, 'android.widget.ImageButton')))
    btn_submit.click()
    
finally:
    driver.quit()