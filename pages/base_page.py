"""
Base Page Object
Common methods for all page objects
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from config.config import Config
from config.logger import logger
import os
from datetime import datetime


class BasePage:
    """Base Page Object with common methods"""
    
    def __init__(self, driver):
        self.driver = driver
        self.config = Config
        self.wait = WebDriverWait(driver, self.config.EXPLICIT_WAIT)
    
    def navigate_to(self, url):
        """Navigate to URL"""
        logger.info(f"Navigating to: {url}")
        self.driver.get(url)
    
    def wait_for_element(self, locator):
        """Wait for element to be visible"""
        logger.debug(f"Waiting for element: {locator}")
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_clickable(self, locator):
        """Wait for element to be clickable"""
        logger.debug(f"Waiting for element to be clickable: {locator}")
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def click(self, locator):
        """Click on element"""
        element = self.wait_for_element_clickable(locator)
        logger.info(f"Clicking on: {locator}")
        element.click()
    
    def type(self, locator, text, clear=True):
        """Type text into input field"""
        element = self.wait_for_element(locator)
        if clear:
            element.clear()
        logger.info(f"Typing '{text}' into: {locator}")
        element.send_keys(text)
    
    def get_text(self, locator):
        """Get text content of element"""
        element = self.wait_for_element(locator)
        logger.debug(f"Getting text from: {locator}")
        return element.text
    
    def is_visible(self, locator, timeout=5):
        """Check if element is visible"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
    
    def is_element_present(self, locator):
        """Check if element exists in DOM"""
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
    
    def get_attribute(self, locator, attribute):
        """Get attribute value"""
        element = self.wait_for_element(locator)
        logger.debug(f"Getting attribute '{attribute}' from: {locator}")
        return element.get_attribute(attribute)
    
    def get_current_url(self):
        """Get current URL"""
        return self.driver.current_url
    
    def get_title(self):
        """Get page title"""
        return self.driver.title
    
    def take_screenshot(self, test_name):
        """Take screenshot"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{timestamp}.png"
        filepath = os.path.join(self.config.SCREENSHOT_PATH, filename)
        
        # Ensure screenshot directory exists
        os.makedirs(self.config.SCREENSHOT_PATH, exist_ok=True)
        
        logger.info(f"Taking screenshot: {filename}")
        self.driver.save_screenshot(filepath)
        logger.info(f"📸 Screenshot saved: {filepath}")
        return filepath
    
    def wait_for(self, seconds):
        """Wait for specified seconds"""
        import time
        logger.info(f"Waiting for {seconds} seconds")
        time.sleep(seconds)
    
    def refresh(self):
        """Refresh page"""
        logger.info("Refreshing page")
        self.driver.refresh()
    
    def execute_script(self, script, *args):
        """Execute JavaScript"""
        logger.debug("Executing JavaScript")
        return self.driver.execute_script(script, *args)
    
    def scroll_to_element(self, locator):
        """Scroll to element"""
        element = self.driver.find_element(*locator)
        logger.info(f"Scrolling to element: {locator}")
        self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
        self.wait_for(0.5)
    
    def clear_field(self, locator):
        """Clear input field"""
        element = self.wait_for_element(locator)
        logger.debug(f"Clearing field: {locator}")
        element.clear()
    
    def is_enabled(self, locator):
        """Check if element is enabled"""
        element = self.wait_for_element(locator)
        return element.is_enabled()
    
    def get_elements(self, locator):
        """Get all elements matching locator"""
        return self.driver.find_elements(*locator)
    
    def get_element_count(self, locator):
        """Get count of elements"""
        elements = self.get_elements(locator)
        return len(elements)
    
    def hover(self, locator):
        """Hover over element"""
        element = self.wait_for_element(locator)
        logger.info(f"Hovering over: {locator}")
        ActionChains(self.driver).move_to_element(element).perform()
    
    def double_click(self, locator):
        """Double click on element"""
        element = self.wait_for_element_clickable(locator)
        logger.info(f"Double clicking on: {locator}")
        ActionChains(self.driver).double_click(element).perform()
