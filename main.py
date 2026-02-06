from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Define driver options
options = Options()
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

input("Press enter to continue...")
driver.quit()