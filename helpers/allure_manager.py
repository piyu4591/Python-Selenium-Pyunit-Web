"""
Allure Manager
Allure reporting integration for unittest
"""

import allure
from functools import wraps


def allure_test(title=None, description=None, severity=None, feature=None, story=None):
    """
    Decorator to add Allure annotations to unittest test methods
    
    Usage:
        @allure_test(
            title="Test Login",
            description="Verify successful login",
            severity=allure.severity_level.CRITICAL,
            feature="Login",
            story="User Authentication"
        )
        def test_login(self):
            pass
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Add Allure annotations
            if title:
                allure.dynamic.title(title)
            if description:
                allure.dynamic.description(description)
            if severity:
                allure.dynamic.severity(severity)
            if feature:
                allure.dynamic.feature(feature)
            if story:
                allure.dynamic.story(story)
            
            # Execute test
            return func(*args, **kwargs)
        return wrapper
    return decorator


def step(title):
    """Allure step decorator"""
    return allure.step(title)


def attach_screenshot(driver, name="Screenshot"):
    """Attach screenshot to Allure report"""
    allure.attach(
        driver.get_screenshot_as_png(),
        name=name,
        attachment_type=allure.attachment_type.PNG
    )


def attach_text(text, name="Text"):
    """Attach text to Allure report"""
    allure.attach(
        text,
        name=name,
        attachment_type=allure.attachment_type.TEXT
    )


def attach_html(html, name="HTML"):
    """Attach HTML to Allure report"""
    allure.attach(
        html,
        name=name,
        attachment_type=allure.attachment_type.HTML
    )
