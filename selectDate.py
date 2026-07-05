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

    # 1. Scroll ke bawah dan menunggu sampai tombol Date BISA DIKLIK (clickable)
    scroll_command = (
        'new UiScrollable(new UiSelector().scrollable(true))'
        '.scrollIntoView(new UiSelector().resourceId("com.code2lead.kwad:id/Date"))' # Button di bawah yang ingin di click
    )
    # Gunakan AppiumBy.ANDROID_UIAUTOMATOR untuk menjalankan perintah scroll di atas
    btn_click = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, scroll_command)))
    btn_click.click()

    
    # 2. Menunggu sampai button di layar (presence of element)
    btn = wait.until(EC.presence_of_element_located((AppiumBy.ID, 'android:id/date_picker_header_year')))
    btn.click()
    
    # 3. Scroll sampai tahun 2020 ketemu
    scroll_command = (
        'new UiScrollable(new UiSelector().scrollable(true))'
        '.scrollIntoView(new UiSelector().text("2020"))' # Button di bawah yang ingin di click
    )
    # Gunakan AppiumBy.ANDROID_UIAUTOMATOR untuk menjalankan perintah scroll di atas
    scroll_years = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, scroll_command)))
    scroll_years.click()

    # 4. Pilih Tanggal yang di inginkan
    select_date = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, '//android.view.View[@content-desc="15 July 2020"]')))
    select_date.click()

    
finally:
    driver.quit()