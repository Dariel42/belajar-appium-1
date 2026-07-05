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

    # 1. Menunggu sampai tombol EnterValue BISA DIKLIK (clickable)
    btn_enter_value = wait.until(EC.element_to_be_clickable((AppiumBy.ID, 'com.code2lead.kwad:id/ContactUs')))
    btn_enter_value.click()
    
    # 2. Menunggu sampai kolom input MUNCUL DI LAYAR (presence of element) sebelum diisi teks
    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Et2')))
    input_field.send_keys('Dariel Ferbiansyah')

    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Et3')))
    input_field.send_keys('darielferbiansyah82@gmail.com')

    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Et6')))
    input_field.send_keys('Tangerang')

    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Et7')))
    input_field.send_keys('081383408939')
    
    # 3. Menunggu sampai tombol Submit BISA DIKLIK
    btn_submit = wait.until(EC.element_to_be_clickable((AppiumBy.ID, 'com.code2lead.kwad:id/Btn2')))
    btn_submit.click()
    
finally:
    driver.quit()