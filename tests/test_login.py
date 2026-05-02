"""
Login Tests
Comprehensive login functionality test cases
"""

import unittest
from tests.base_test import BaseTest
from pages.login_page import LoginPage
from config.config import Config
from config.logger import logger, log_test_start, log_test_end


class LoginTests(BaseTest):
    """Login Test Cases"""
    
    def setUp(self):
        """Set up before each test"""
        super().setUp()
        self.login_page = LoginPage(self.driver)
    
    def test_01_successful_login(self):
        """TC-001: Verify successful login with valid credentials"""
        log_test_start("TC-001: Successful login with valid credentials")
        
        self.login_page.navigate_to_login_page()
        self.assertTrue(self.login_page.is_login_form_displayed(), "Login form should be displayed")
        
        self.login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        
        self.assertTrue(self.login_page.verify_successful_login(), "Login should be successful")
        message = self.login_page.get_flash_message()
        self.assertIn("You logged into a secure area!", message, "Should show success message")
        self.assertEqual(self.login_page.get_page_header(), "Secure Area", "Should be on secure area page")
        
        log_test_end("TC-001", "PASSED")
    
    def test_02_invalid_username(self):
        """TC-002: Verify login fails with invalid username"""
        log_test_start("TC-002: Login fails with invalid username")
        
        self.login_page.navigate_to_login_page()
        self.login_page.login(Config.INVALID_USERNAME, Config.VALID_PASSWORD)
        
        self.assertTrue(self.login_page.verify_failed_login(), "Login should fail")
        message = self.login_page.get_flash_message()
        self.assertIn("Your username is invalid!", message, "Should show invalid username message")
        
        log_test_end("TC-002", "PASSED")
    
    def test_03_invalid_password(self):
        """TC-003: Verify login fails with invalid password"""
        log_test_start("TC-003: Login fails with invalid password")
        
        self.login_page.navigate_to_login_page()
        self.login_page.login(Config.VALID_USERNAME, Config.INVALID_PASSWORD)
        
        self.assertTrue(self.login_page.verify_failed_login(), "Login should fail")
        message = self.login_page.get_flash_message()
        self.assertIn("Your password is invalid!", message, "Should show invalid password message")
        
        log_test_end("TC-003", "PASSED")
    
    def test_04_empty_credentials(self):
        """TC-004: Verify login fails with empty credentials"""
        log_test_start("TC-004: Login fails with empty credentials")
        
        self.login_page.navigate_to_login_page()
        self.login_page.click_login_button()
        
        self.assertTrue(self.login_page.verify_failed_login(), "Login should fail")
        
        log_test_end("TC-004", "PASSED")
    
    def test_05_successful_logout(self):
        """TC-005: Verify successful logout after login"""
        log_test_start("TC-005: Successful logout after login")
        
        # Login first
        self.login_page.navigate_to_login_page()
        self.login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        self.assertTrue(self.login_page.verify_successful_login(), "Login should be successful")
        
        # Logout
        self.login_page.logout()
        self.assertTrue(self.login_page.is_login_form_displayed(), "Should be back on login page")
        message = self.login_page.get_flash_message()
        self.assertIn("You logged out of the secure area!", message, "Should show logout message")
        
        log_test_end("TC-005", "PASSED")
    
    def test_06_login_page_elements(self):
        """TC-006: Verify login page elements are displayed"""
        log_test_start("TC-006: Login page elements validation")
        
        self.login_page.navigate_to_login_page()
        
        self.assertEqual(self.login_page.get_page_header(), "Login Page", "Should show login page header")
        self.assertTrue(self.login_page.is_username_field_enabled(), "Username field should be enabled")
        self.assertTrue(self.login_page.is_password_field_enabled(), "Password field should be enabled")
        self.assertEqual(self.login_page.get_password_field_type(), "password", "Password field should be masked")
        self.assertTrue(self.login_page.is_login_button_enabled(), "Login button should be enabled")
        
        log_test_end("TC-006", "PASSED")
    
    def test_07_special_characters(self):
        """TC-007: Verify login with special characters in username"""
        log_test_start("TC-007: Login with special characters")
        
        self.login_page.navigate_to_login_page()
        self.login_page.login("user@#$%", Config.VALID_PASSWORD)
        
        self.assertTrue(self.login_page.verify_failed_login(), "Login should fail")
        
        log_test_end("TC-007", "PASSED")
    
    def test_08_case_sensitivity(self):
        """TC-008: Verify username is case sensitive"""
        log_test_start("TC-008: Case sensitivity of credentials")
        
        self.login_page.navigate_to_login_page()
        self.login_page.login(Config.VALID_USERNAME.upper(), Config.VALID_PASSWORD)
        
        self.assertTrue(self.login_page.verify_failed_login(), "Login should fail with uppercase username")
        
        log_test_end("TC-008", "PASSED")
    
    def test_09_clear_form(self):
        """TC-009: Verify clear login form functionality"""
        log_test_start("TC-009: Clear login form")
        
        self.login_page.navigate_to_login_page()
        self.login_page.enter_username("testuser")
        self.login_page.enter_password("testpass")
        self.login_page.clear_login_form()
        self.login_page.enter_username("newuser")
        
        self.assertIn("/login", self.login_page.get_current_url(), "Should still be on login page")
        
        log_test_end("TC-009", "PASSED")
    
    def test_10_page_title(self):
        """TC-010: Verify page title"""
        log_test_start("TC-010: Page title verification")
        
        self.login_page.navigate_to_login_page()
        title = self.login_page.get_title()
        
        self.assertIn("The Internet", title, "Page title should contain 'The Internet'")
        
        log_test_end("TC-010", "PASSED")


if __name__ == '__main__':
    unittest.main(verbosity=2)
