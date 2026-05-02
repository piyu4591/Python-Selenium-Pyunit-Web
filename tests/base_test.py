"""
Base Test Class
Base class for all test cases with setup and teardown
"""

import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from config.config import Config
from config.logger import logger, separator
from helpers.api_helper import api_helper


class BaseTest(unittest.TestCase):
    """Base Test Class with common setup and teardown"""
    
    driver = None
    
    @classmethod
    def setUpClass(cls):
        """Set up before all tests"""
        separator()
        logger.info("🚀 Starting Test Suite: PyUnit + Selenium Framework")
        separator()
        logger.info(f"📅 Environment: {Config.ENVIRONMENT}")
        logger.info(f"🔗 Base URL: {Config.BASE_URL}")
        logger.info(f"🌐 Browser: {Config.BROWSER}")
        logger.info(f"👁️  Headless: {Config.HEADLESS}")
        separator()
        
        # Initialize API Helper
        api_helper.before_all_tests()
        
        # Create WebDriver
        logger.info(f"🌐 Launching {Config.BROWSER} browser...")
        cls.driver = cls._create_driver()
        
        # Set timeouts
        cls.driver.implicitly_wait(Config.IMPLICIT_WAIT)
        cls.driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        
        # Maximize window
        cls.driver.maximize_window()
        
        logger.info("✅ Browser launched successfully")
    
    @classmethod
    def _create_driver(cls):
        """Create WebDriver instance using Selenium Manager (Selenium 4.6+)"""
        browser = Config.BROWSER.lower()
        
        if browser == 'firefox':
            options = FirefoxOptions()
            if Config.HEADLESS:
                options.add_argument('--headless')
            return webdriver.Firefox(options=options)
        elif browser == 'edge':
            options = EdgeOptions()
            if Config.HEADLESS:
                options.add_argument('--headless')
            return webdriver.Edge(options=options)
        else:  # chrome (default)
            options = ChromeOptions()
            if Config.HEADLESS:
                options.add_argument('--headless=new')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-extensions')
            options.add_argument(f'--window-size={Config.WINDOW_SIZE[0]},{Config.WINDOW_SIZE[1]}')
            
            # Selenium 4.6+ has built-in Selenium Manager - no need for webdriver-manager!
            return webdriver.Chrome(options=options)
    
    def setUp(self):
        """Set up before each test"""
        api_helper.mark_test_start()
    
    def tearDown(self):
        """Tear down after each test"""
        test_name = self._testMethodName
        
        # Determine test status - compatible with both unittest and pytest
        status = 'PASSED'
        error_message = None
        
        try:
            # Try to get result from unittest
            if hasattr(self, '_outcome'):
                result = self.defaultTestResult()
                self._feedErrorsToResult(result, self._outcome.errors)
            else:
                result = self.defaultTestResult()
            
            # Check for failures or errors
            if hasattr(result, 'failures') and result.failures:
                for test, traceback in result.failures:
                    if test_name in str(test):
                        status = 'FAILED'
                        error_message = str(traceback)
                        break
            
            if hasattr(result, 'errors') and result.errors:
                for test, traceback in result.errors:
                    if test_name in str(test):
                        status = 'ERROR'
                        error_message = str(traceback)
                        break
        except:
            # If we can't determine status, assume passed
            status = 'PASSED'
        
        # Take screenshot on failure
        if status in ['FAILED', 'ERROR'] and Config.SCREENSHOT_ON_FAILURE:
            try:
                from pages.base_page import BasePage
                base_page = BasePage(self.driver)
                base_page.take_screenshot(test_name)
            except Exception as e:
                logger.error(f"Failed to capture screenshot: {str(e)}")
        
        # Report to API
        api_helper.after_each_test(test_name, status, error_message)
    
    @classmethod
    def tearDownClass(cls):
        """Tear down after all tests"""
        if cls.driver:
            logger.info("🔚 Closing browser...")
            cls.driver.quit()
            logger.info("✅ Browser closed successfully")
        
        # Update pipeline run
        api_helper.after_all_tests()
        
        separator()
        logger.info("🏁 Test Suite Completed: PyUnit + Selenium Framework")
        separator()