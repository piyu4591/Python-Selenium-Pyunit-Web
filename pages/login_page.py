"""
Login Page Object
Page object for login functionality
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import Config
from config.logger import logger, step, verify


class LoginPage(BasePage):
    """Login Page Object"""
    
    # Locators
    USERNAME_INPUT = (By.ID, 'username')
    PASSWORD_INPUT = (By.ID, 'password')
    LOGIN_BUTTON = (By.CSS_SELECTOR, 'button[type="submit"]')
    FLASH_MESSAGE = (By.ID, 'flash')
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, '.flash.success')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '.flash.error')
    LOGOUT_BUTTON = (By.CSS_SELECTOR, 'a[href="/logout"]')
    PAGE_HEADER = (By.TAG_NAME, 'h2')
    LOGIN_FORM = (By.ID, 'login')
    
    def __init__(self, driver):
        super().__init__(driver)
        self.login_url = f"{Config.BASE_URL}/login"
        self.secure_area_url = f"{Config.BASE_URL}/secure"
    
    def navigate_to_login_page(self):
        """Navigate to login page"""
        step("Navigating to login page")
        self.navigate_to(self.login_url)
        self.wait_for_element(self.LOGIN_FORM)
        verify("Login page loaded successfully")
    
    def enter_username(self, username):
        """Enter username"""
        step(f"Entering username: {username}")
        self.type(self.USERNAME_INPUT, username)
    
    def enter_password(self, password):
        """Enter password"""
        step("Entering password")
        self.type(self.PASSWORD_INPUT, password)
    
    def click_login_button(self):
        """Click login button"""
        step("Clicking login button")
        self.click(self.LOGIN_BUTTON)
        self.wait_for(1)
    
    def login(self, username, password):
        """Perform login"""
        step(f"Performing login with username: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
    
    def get_flash_message(self):
        """Get flash message text"""
        step("Getting flash message")
        self.wait_for_element(self.FLASH_MESSAGE)
        message = self.get_text(self.FLASH_MESSAGE)
        return message.replace('×', '').strip()
    
    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        step("Checking for success message")
        return self.is_visible(self.SUCCESS_MESSAGE)
    
    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        step("Checking for error message")
        return self.is_visible(self.ERROR_MESSAGE)
    
    def is_logout_button_displayed(self):
        """Check if logout button is displayed"""
        step("Checking for logout button")
        return self.is_visible(self.LOGOUT_BUTTON)
    
    def get_page_header(self):
        """Get page header text"""
        step("Getting page header")
        return self.get_text(self.PAGE_HEADER)
    
    def logout(self):
        """Perform logout"""
        step("Clicking logout button")
        self.click(self.LOGOUT_BUTTON)
        self.wait_for(1)
    
    def verify_successful_login(self):
        """Verify successful login"""
        verify("Verifying successful login")
        
        is_on_secure_area = '/secure' in self.get_current_url()
        has_success_message = self.is_success_message_displayed()
        has_logout_button = self.is_logout_button_displayed()
        
        is_successful = is_on_secure_area and has_success_message and has_logout_button
        
        if is_successful:
            verify("Login successful - All conditions met")
        else:
            logger.error("Login verification failed")
            logger.error(f"On secure area: {is_on_secure_area}")
            logger.error(f"Has success message: {has_success_message}")
            logger.error(f"Has logout button: {has_logout_button}")
        
        return is_successful
    
    def verify_failed_login(self):
        """Verify failed login"""
        verify("Verifying failed login")
        
        is_on_login_page = '/login' in self.get_current_url()
        has_error_message = self.is_error_message_displayed()
        
        is_failed = is_on_login_page and has_error_message
        
        if is_failed:
            verify("Login failed as expected")
        
        return is_failed
    
    def clear_login_form(self):
        """Clear login form"""
        step("Clearing login form")
        self.clear_field(self.USERNAME_INPUT)
        self.clear_field(self.PASSWORD_INPUT)
    
    def is_login_form_displayed(self):
        """Check if login form is displayed"""
        return self.is_visible(self.LOGIN_FORM)
    
    def get_password_field_type(self):
        """Get password field type"""
        return self.get_attribute(self.PASSWORD_INPUT, 'type')
    
    def is_username_field_enabled(self):
        """Check if username field is enabled"""
        return self.is_enabled(self.USERNAME_INPUT)
    
    def is_password_field_enabled(self):
        """Check if password field is enabled"""
        return self.is_enabled(self.PASSWORD_INPUT)
    
    def is_login_button_enabled(self):
        """Check if login button is enabled"""
        return self.is_enabled(self.LOGIN_BUTTON)
