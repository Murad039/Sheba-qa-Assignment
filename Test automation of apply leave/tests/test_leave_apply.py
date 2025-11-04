import pytest
from playwright.sync_api import Page
from pages.Apply_leave import OrangeHRMPage

def test_login_and_apply_leave(page: Page):
    orange = OrangeHRMPage(page)
    
    orange.login("Admin", "admin123")
     
    orange.navigate_to_apply_leave()
    
    orange.apply_leave(leave_type="CAN - FMLA", day="6", comment="Test automation")
    
   