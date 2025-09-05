from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# Set up the WebDriver
driver = webdriver.Chrome()  # Ensure ChromeDriver is correctly installed
driver.maximize_window()

# Global timeout setting
TIMEOUT = 10

# Function to handle login process
def login_test(site_name, email_locator, password_locator, login_button_locator, email, password):
    print(f"\nStarting Login Test for {site_name}...")
    try:
        WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located(email_locator)
        ).send_keys(email)
        driver.find_element(*password_locator).send_keys(password)
        driver.find_element(*login_button_locator).click()

        # Check if login succeeded
        if "Welcome" in driver.page_source or "My Account" in driver.page_source:
            print(f"Login Test Case Passed for {site_name}")
        else:
            print(f"Login Test Case Failed for {site_name}")
    except TimeoutException:
        print(f"Login elements not found on {site_name}.")

# Function to search for a product
def search_test(site_name, search_box_locator, product_name):
    print(f"\nStarting Product Search Test for {site_name}...")
    try:
        search_box = WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located(search_box_locator)
        )
        search_box.send_keys(product_name)
        search_box.send_keys(Keys.RETURN)
        print(f"Performed search for '{product_name}' on {site_name}.")

        # Verify if search results are loaded
        if product_name.lower() in driver.page_source.lower():
            print(f"Search Product Test Case Passed for {site_name}")
        else:
            print(f"Search Product Test Case Failed for {site_name}")
    except TimeoutException:
        print(f"Search box not found on {site_name}.")

# Function to add a product to the cart
def add_to_cart_test(site_name, product_locator, add_to_cart_locator, expected_cart_count_locator):
    print(f"\nStarting Add-to-Cart Test for {site_name}...")
    try:
        product = WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located(product_locator)
        )
        product.click()
        print(f"Clicked on product on {site_name}.")

        add_to_cart_button = WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located(add_to_cart_locator)
        )
        add_to_cart_button.click()
        print(f"Added product to cart on {site_name}.")

        # Check if cart count increased
        cart_count = WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located(expected_cart_count_locator)
        ).text
        if cart_count == "1":
            print(f"Add-to-Cart Test Case Passed for {site_name}")
        else:
            print(f"Add-to-Cart Test Case Failed for {site_name}")
    except TimeoutException:
        print(f"Add-to-Cart elements not found on {site_name}.")

# Function to validate cart
def validate_cart_test(site_name, cart_button_locator, expected_product_name):
    print(f"\nStarting Cart Validation Test for {site_name}...")
    try:
        cart_button = WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located(cart_button_locator)
        )
        cart_button.click()
        print(f"Opened cart on {site_name}.")

        # Verify product exists in the cart
        if expected_product_name.lower() in driver.page_source.lower():
            print(f"Cart Validation Test Case Passed for {site_name}")
        else:
            print(f"Cart Validation Test Case Failed for {site_name}")
    except TimeoutException:
        print(f"Cart elements not found on {site_name}.")

# Flipkart Test Cases
try:
    print("\n=== Testing Flipkart ===")
    driver.get("https://www.flipkart.com")
    print("Opened Flipkart.")

    # Dismiss Flipkart's login popup
    try:
        close_popup = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CLASS_NAME, "_2doB4z"))
        )
        close_popup.click()
        print("Dismissed Flipkart's login popup.")
    except TimeoutException:
        print("No popup to dismiss on Flipkart.")

    # Test Cases for Flipkart
    search_test(
        site_name="Flipkart",
        search_box_locator=(By.NAME, "q"),
        product_name="laptops"
    )
    # Add-to-cart and validation tests for Flipkart (example locators need customization)
    add_to_cart_test(
        site_name="Flipkart",
        product_locator=(By.CLASS_NAME, "_4rR01T"),  # Example locator for product
        add_to_cart_locator=(By.CLASS_NAME, "_2KpZ6l._2U9uOA"),  # Example locator for 'Add to Cart'
        expected_cart_count_locator=(By.CLASS_NAME, "_3LH3xo")
    )
    validate_cart_test(
        site_name="Flipkart",
        cart_button_locator=(By.CLASS_NAME, "_2dq3mY"),  # Example locator for cart
        expected_product_name="Laptop"
    )

    # Amazon Test Cases
    print("\n=== Testing Amazon ===")
    driver.get("https://www.amazon.in")
    print("Opened Amazon.")

    # Test Cases for Amazon
    search_test(
        site_name="Amazon",
        search_box_locator=(By.ID, "twotabsearchtextbox"),
        product_name="headphones"
    )
    # Add-to-cart and validation tests for Amazon (example locators need customization)
    add_to_cart_test(
        site_name="Amazon",
        product_locator=(By.CLASS_NAME, "s-title-instructions-style"),  # Example locator for product
        add_to_cart_locator=(By.ID, "add-to-cart-button"),  # Example locator for 'Add to Cart'
        expected_cart_count_locator=(By.ID, "nav-cart-count")
    )
    validate_cart_test(
        site_name="Amazon",
        cart_button_locator=(By.ID, "nav-cart"),
        expected_product_name="Headphones"
    )

except Exception as e:
    print(f"An unexpected error occurred: {e}")

# Prevent script termination
input("\nBrowser is left open. Press Enter to close it manually...")
