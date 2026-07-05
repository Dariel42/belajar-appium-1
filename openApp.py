from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

# 1. Menggunakan UiAutomator2Options sebagai standar baru
options = UiAutomator2Options()
options.platform_name = 'Android'
options.automation_name = 'UiAutomator2'
options.device_name = 'VirtualDevice'
# options.platform_version = '14' # Opsional: Hapus atau sesuaikan versi Android Anda. (Versi 17 belum ada)
options.app_package = 'com.code2lead.kwad'
options.app_activity = 'com.code2lead.kwad.MainActivity'

# 2. Inisialisasi driver dengan URL baru (tanpa /wd/hub) dan options
driver = webdriver.Remote('http://127.0.0.1:4723', options=options)

try:
    # 3. Menggunakan sintaks AppiumBy.ID
    driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/EnterValue').click()
    time.sleep(2) 

    driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/Et1').send_keys('Hello Appium')
    time.sleep(2) 

    driver.find_element(AppiumBy.ID, 'com.code2lead.kwad:id/Btn1').click()
    time.sleep(2) 
    
finally:
    # Sangat disarankan untuk selalu menutup sesi setelah selesai
    driver.quit()