#!/data/data/com.termux/files/usr/bin/python3
import random
import string
import sqlite3
import time
from datetime import datetime, timedelta
import requests
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import undetected_chromedriver as uc

print("Instagram Account Creator for Termux")
print("====================================")

# Database setup
def init_db():
    conn = sqlite3.connect('instagram_accounts.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS accounts
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  email TEXT NOT NULL,
                  username TEXT NOT NULL,
                  password TEXT NOT NULL,
                  phone_number TEXT NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

def save_account(email, username, password, phone_number):
    conn = sqlite3.connect('instagram_accounts.db')
    c = conn.cursor()
    c.execute("INSERT INTO accounts (email, username, password, phone_number) VALUES (?, ?, ?, ?)",
              (email, username, password, phone_number))
    conn.commit()
    conn.close()
    return True

# Utility functions
def generate_random_email():
    domains = ["gmail.com", "outlook.com", "yahoo.com", "hotmail.com"]
    username_length = random.randint(8, 15)
    username = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(username_length))
    domain = random.choice(domains)
    return f"{username}@{domain}"

def generate_random_username():
    prefixes = ["user", "cool", "super", "mega", "ultra", "epic", "awesome", "pro", "star", "king"]
    suffix_length = random.randint(6, 10)
    suffix = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(suffix_length))
    return f"{random.choice(prefixes)}_{suffix}"

def generate_strong_password():
    length = random.randint(12, 16)
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for _ in range(length))

def generate_random_birthdate():
    # Generate a birthdate for someone between 18 and 40 years old
    end_date = datetime.now() - timedelta(days=365*18)
    start_date = end_date - timedelta(days=365*22)
    random_date = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )
    return random_date

def setup_driver():
    print("Setting up browser...")
    options = Options()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--headless')  # Run in headless mode for Termux
    
    driver = uc.Chrome(options=options)
    return driver

def create_instagram_account():
    print("Instagram Account Creation Process")
    print("==================================")
    
    # Get phone number from user
    phone_number = input("Enter your phone number (with country code, e.g., +1234567890): ").strip()
    
    # Validate phone number
    if not (phone_number.startswith('+') and len(phone_number) > 8):
        print("Invalid phone number format. Please include country code (e.g., +1234567890)")
        return
    
    # Generate account details
    email = generate_random_email()
    username = generate_random_username()
    password = generate_strong_password()
    
    print("\nGenerated Account Details:")
    print(f"Email: {email}")
    print(f"Username: {username}")
    print(f"Password: {password}")
    print(f"Phone: {phone_number}")
    
    # Set up browser
    driver = setup_driver()
    
    try:
        print("Navigating to Instagram signup page...")
        driver.get("https://www.instagram.com/accounts/emailsignup/")
        
        # Wait for page to load
        time.sleep(5)
        
        # Fill phone number
        print("Filling phone number...")
        phone_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "phoneNumber"))
        )
        phone_field.send_keys(phone_number)
        
        # Click next
        next_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
        next_btn.click()
        time.sleep(3)
        
        # Fill email
        print("Filling email...")
        email_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "email"))
        )
        email_field.send_keys(email)
        
        # Fill full name
        print("Filling full name...")
        fullname_field = driver.find_element(By.NAME, "fullName")
        fullname_field.send_keys(username)
        
        # Fill username
        print("Filling username...")
        username_field = driver.find_element(By.NAME, "username")
        username_field.send_keys(username)
        
        # Fill password
        print("Filling password...")
        password_field = driver.find_element(By.NAME, "password")
        password_field.send_keys(password)
        
        # Click next
        next_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
        next_btn.click()
        time.sleep(3)
        
        # Handle birthdate
        print("Setting birthdate...")
        birthdate = generate_random_birthdate()
        
        # Select month
        month_select = driver.find_element(By.XPATH, "//select[@title='Month']")
        month_select.send_keys(str(birthdate.month))
        
        # Fill day
        day_field = driver.find_element(By.XPATH, "//input[@aria-label='Day']")
        day_field.send_keys(str(birthdate.day))
        
        # Fill year
        year_field = driver.find_element(By.XPATH, "//input[@aria-label='Year']")
        year_field.send_keys(str(birthdate.year))
        
        # Click next
        next_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
        next_btn.click()
        time.sleep(3)
        
        # Wait for OTP page
        print("Waiting for OTP page...")
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Confirmation code']"))
        )
        
        print("\nAccount created successfully!")
        print("Please check your phone for the verification code.")
        
        # Ask for OTP
        otp_code = input("Enter the OTP code you received: ").strip()
        
        if otp_code:
            # Fill OTP
            otp_field = driver.find_element(By.XPATH, "//input[@placeholder='Confirmation code']")
            otp_field.send_keys(otp_code)
            
            # Click next
            next_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
            next_btn.click()
            time.sleep(3)
            
            # Check if verification was successful
            try:
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, "//h2[contains(text(), 'Welcome')]"))
                )
                print("OTP verification successful!")
                
                # Save account to database
                save_account(email, username, password, phone_number)
                
                print("\nAccount details saved successfully!")
                print(f"Email: {email}")
                print(f"Username: {username}")
                print(f"Password: {password}")
                print(f"Phone: {phone_number}")
                
            except:
                print("OTP verification may have failed. Please check the code and try again.")
        
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        print("Please try again later.")
    
    finally:
        driver.quit()

def main():
    init_db()
    
    while True:
        print("\nInstagram Account Creator Menu")
        print("1. Create new Instagram account")
        print("2. View saved accounts")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            create_instagram_account()
        elif choice == "2":
            # View saved accounts
            conn = sqlite3.connect('instagram_accounts.db')
            c = conn.cursor()
            c.execute("SELECT * FROM accounts ORDER BY created_at DESC")
            accounts = c.fetchall()
            conn.close()
            
            if not accounts:
                print("No accounts found in database.")
            else:
                print("\nSaved Instagram Accounts:")
                print("=" * 50)
                for account in accounts:
                    print(f"ID: {account[0]}")
                    print(f"Email: {account[1]}")
                    print(f"Username: {account[2]}")
                    print(f"Password: {account[3]}")
                    print(f"Phone: {account[4]}")
                    print(f"Created: {account[5]}")
                    print("-" * 30)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    # Check if running on Termux
    try:
        with open('/data/data/com.termux/files/home/.termux-info', 'r'):
            pass
        print("Termux environment detected.")
    except:
        print("Warning: This script is designed for Termux on Android.")
        response = input("Do you want to continue anyway? (y/N): ").strip().lower()
        if response != 'y':
            exit()
    
    main()