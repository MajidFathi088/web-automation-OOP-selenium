from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

# Define driver options
options = Options()

# Get the project directory and set it for download directory
download_path = os.getcwd()
prefs = {'download.default_directory':download_path}
options.add_experimental_option('prefs', prefs)

driver = webdriver.Chrome(options=options)

# Load the webpage
driver.get('https://demoqa.com/login')

# Locate username, password and login button
username_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'userName')))
password_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'password')))
#login_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'login')))
login_button = driver.find_element(By.ID, 'login')

# Fill in username and password and click on login button
username_field.send_keys('Kianik088')
password_field.send_keys('gUvFca!sZ7Mc9VP')
#login_button.click()
driver.execute_script("arguments[0].click();", login_button)

# Locate the elements dropdown and text box
elements = (WebDriverWait(driver, 10).
            until(EC.visibility_of_element_located((By.XPATH,
            '//*[@id="app"]/div/div/div/div[1]/div/div/div[1]/span/div'))))
elements.click()
text_box = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'item-0')))
text_box.click()

# Locate the form fields and submit button
fullname_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'userName')))
email_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'userEmail')))
current_address_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'currentAddress')))
permanent_address_field = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'permanentAddress')))
submit_button = driver.find_element(By.ID, 'submit')


# Fill in the form
fullname_field.send_keys('Ahmad Kiani')
email_field.send_keys('kianik114@gmail.com')
current_address_field.send_keys('germany')
permanent_address_field.send_keys('new york')
driver.execute_script("arguments[0].click();", submit_button)

# Locate the download section and download button
upload_download = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, 'item-7')))
upload_download.click()
download_button = driver.find_element(By.ID, 'downloadButton')
driver.execute_script("arguments[0].click();", download_button)

input("Press enter to continue...")
driver.quit()