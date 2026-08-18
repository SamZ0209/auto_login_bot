import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

site_Config = {
    "heroku" :{
        "url": "https://the-internet.herokuapp.com/login",
        "username_field": (By.NAME, "username"),
        "password_field": (By.NAME, "password"),
        "login_button": (By.CSS_SELECTOR, "button[type='submit']")
        },
    
    "github": {
        "url": "https://github.com/login",
        "username_field": (By.ID, "login_field"),
        "password_field": (By.ID, "password"),
        "login_button": (By.NAME, "commit")
    }
}

def auto_login(config, username, password):
    # print(f"Attempting to log in to {url} with username: {username} and password: {password}")
    driver = webdriver.Chrome() 
    driver.get(config["url"])
    
    wait = WebDriverWait(driver, 10)
    
    username_f = wait.until(EC.presence_of_element_located(config["username_field"]))
    password_f = driver.find_element(*config["password_field"])
    login_button = driver.find_element(*config["login_button"])

    username_f.send_keys(username)
    password_f.send_keys(password)
    login_button.click()
    time.sleep(5)  
    driver.quit()

if __name__ == "__main__":
    
    # name_to_url = {
    #     "heroku": "https://the-internet.herokuapp.com/login",
    #     "github": "https://github.com/login"
    # }
    site_name = input("Enter the website name: ")
    username = ""
    password = ""
    file_name = "/Users/samuelz/python_Projects/Auto_Login_Bot/login_info.txt"
    with open(file_name, "r") as file:
        
        for line in file:
            line = line.strip()
            site, username, password = line.split(",", 2)
            
            # print(f"Site: {site}, Username: {username}, Password: {password}")
            
            if site in site_Config and site == site_name:
                auto_login(site_Config[site_name], username, password)
                break
            
        print(f"No URL found for {site_name}. Please check the login_info.txt file.")         
                
            
         
    
    # auto_login(url, username, password)
    
    
    