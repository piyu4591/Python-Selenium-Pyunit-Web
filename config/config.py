"""
Configuration Manager
Central configuration for the PyUnit Selenium framework
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Framework Configuration"""
    
    # Base URL
    BASE_URL = os.getenv('BASE_URL', 'https://the-internet.herokuapp.com')
    
    # Browser Configuration
    BROWSER = os.getenv('BROWSER', 'chrome').lower()
    HEADLESS = os.getenv('HEADLESS', 'true').lower() == 'true'
    WINDOW_SIZE = (1920, 1080)
    
    # Timeouts (in seconds)
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', '10'))
    EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', '30'))
    PAGE_LOAD_TIMEOUT = int(os.getenv('PAGE_LOAD_TIMEOUT', '30'))
    
    # Screenshots
    SCREENSHOT_ON_FAILURE = os.getenv('SCREENSHOT_ON_FAILURE', 'true').lower() == 'true'
    SCREENSHOT_PATH = 'screenshots'
    
    # Test Data
    VALID_USERNAME = os.getenv('VALID_USERNAME', 'tomsmith')
    VALID_PASSWORD = os.getenv('VALID_PASSWORD', 'SuperSecretPassword!')
    INVALID_USERNAME = os.getenv('INVALID_USERNAME', 'invaliduser')
    INVALID_PASSWORD = os.getenv('INVALID_PASSWORD', 'wrongpassword')
    
    # API Configuration
    API_ENABLED = os.getenv('JENKINS_URL') is not None or os.getenv('BUILD_NUMBER') is not None
    API_BASE_URL = os.getenv('API_BASE_URL', 'https://your-api-endpoint.com')
    API_TOKEN = os.getenv('API_TOKEN', '')
    ORG_ID = os.getenv('ORG_ID', '')
    CREATED_BY = os.getenv('CREATED_BY', '')
    
    # Jenkins Configuration
    BUILD_NUMBER = os.getenv('BUILD_NUMBER', '')
    BUILD_URL = os.getenv('BUILD_URL', '')
    JOB_NAME = os.getenv('JOB_NAME', 'pyunit-selenium-framework')
    GIT_BRANCH = os.getenv('GIT_BRANCH', os.getenv('BRANCH_NAME', 'main'))
    GIT_COMMIT = os.getenv('GIT_COMMIT', '')
    TRIGGERED_BY = os.getenv('BUILD_USER', os.getenv('BUILD_USER_ID', 'jenkins'))
    WORKSPACE = os.getenv('WORKSPACE', '')
    
    # Environment
    ENVIRONMENT = os.getenv('ENV', 'test')
    
    @classmethod
    def get_browser_options(cls):
        """Get browser-specific options"""
        if cls.BROWSER == 'chrome':
            from selenium.webdriver.chrome.options import Options
            options = Options()
            if cls.HEADLESS:
                options.add_argument('--headless=new')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-extensions')
            options.add_argument(f'--window-size={cls.WINDOW_SIZE[0]},{cls.WINDOW_SIZE[1]}')
            return options
        elif cls.BROWSER == 'firefox':
            from selenium.webdriver.firefox.options import Options
            options = Options()
            if cls.HEADLESS:
                options.add_argument('--headless')
            return options
        elif cls.BROWSER == 'edge':
            from selenium.webdriver.edge.options import Options
            options = Options()
            if cls.HEADLESS:
                options.add_argument('--headless')
            return options
        else:
            return None
