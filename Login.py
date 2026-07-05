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

    # 1. Scroll ke bawah dan menunggu sampai tombol Login BISA DIKLIK (clickable)
    scroll_command = (
        'new UiScrollable(new UiSelector().scrollable(true))'
        '.scrollIntoView(new UiSelector().resourceId("com.code2lead.kwad:id/Login"))' # Button di bawah yang ingin di click
    )
    
    # Gunakan AppiumBy.ANDROID_UIAUTOMATOR untuk menjalankan perintah scroll di atas
    btn_submit = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, scroll_command)))
    btn_submit.click()

    
    # 2. Menunggu sampai kolom input MUNCUL DI LAYAR (presence of element) sebelum diisi teks
    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Et4')))
    input_field.send_keys('admin@gmail.com')

    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Et5')))
    input_field.send_keys('admin123')
    
    # 3. Menunggu sampai tombol Login BISA DIKLIK
    btn_submit = wait.until(EC.element_to_be_clickable((AppiumBy.ID, 'com.code2lead.kwad:id/Btn3')))
    btn_submit.click()

    # 4. Menunggu sampai kolom input MUNCUL DI LAYAR (presence of element) sebelum diisi teks
    input_field = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'com.code2lead.kwad:id/Edt_admin')))
    input_field.send_keys('Dariel Ferbiansyah')

    # 5.
    btn_submit = wait.until(EC.element_to_be_clickable((AppiumBy.ID, 'com.code2lead.kwad:id/Btn_admin_sub')))
    btn_submit.click()
    
finally:
    driver.quit()