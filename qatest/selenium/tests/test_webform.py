import os

from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# Firefox and geckodriver configuration
geckodriver_path = "/snap/bin/geckodriver"
driver_service = webdriver.FirefoxService(executable_path=geckodriver_path)

# Start session
driver = webdriver.Firefox(service=driver_service)  # Open browser

# Driver configuration
driver.maximize_window()
driver.implicitly_wait(0.5)
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Text interaction
title = driver.title
text_input = driver.find_element(By.ID, "my-text-id")
text_input.send_keys(title)

# Password interaction
password_input = driver.find_element(By.NAME, "my-password")
password_input.send_keys("123456789")

# Enabled/Disabled interaction
is_enabled_input = driver.find_element(By.NAME, "my-disabled").is_enabled()

# Read-only interaction
readonly_text = driver.find_element(By.NAME, "my-readonly").get_attribute("value")

# Textarea interaction
form_elements = driver.find_elements(By.CLASS_NAME, "form-control")
text_area = form_elements[2]
text_area.send_keys(f"{is_enabled_input}\n")
text_area.send_keys(f"{readonly_text}\n")

# Dropdown (select) interaction
select_element = driver.find_element(By.NAME, "my-select")
select = Select(select_element)
select.select_by_visible_text("Two")

# Dropdown (datalist) interaction
datalist = driver.find_element(By.NAME, "my-datalist")
datalist.send_keys("New")
option = driver.find_element(By.CSS_SELECTOR, "#my-options > option:nth-child(2)")
datalist.clear()
datalist.send_keys(option.get_attribute("value"))

# Checkbox interaction
driver.find_element(By.ID, "my-check-1").click()
driver.find_element(By.ID, "my-check-2").click()
driver.find_element(By.ID, "my-check-1").click()

# Radio interaction
is_selected_radio = driver.find_element(By.ID, "my-radio-1").is_selected()
if is_selected_radio:
    driver.find_element(By.ID, "my-radio-2").click()

# Color picker interaction
color_picker_element = driver.find_element(By.NAME, "my-colors")
driver.execute_script("arguments[0].setAttribute('value', '#33D17A')", color_picker_element)

# Date picker interaction
date_picker = driver.find_element(By.NAME, "my-date")
date_picker.send_keys("09/26/2025")
ActionChains(driver)\
    .key_down(Keys.ESCAPE)\
    .key_up(Keys.ESCAPE)\
    .perform()

# Range interaction
range_element = driver.find_element(By.NAME, "my-range")
min_range = int(range_element.get_attribute("min"))
max_range = int(range_element.get_attribute("max"))+1
step_range = int(range_element.get_attribute("step"))
driver.execute_script(f"arguments[0].setAttribute('value', {min_range})", range_element)
for new_value in range(min_range, max_range, step_range):
    driver.execute_script(f"arguments[0].setAttribute('value', {new_value})", range_element)

# File input interaction
upload_file = os.path.abspath(__file__)
driver.find_element(By.NAME, "my-file").send_keys(upload_file)
driver.find_element(By.CSS_SELECTOR, ".btn").click()

# End session
driver.quit()  # Close browser
