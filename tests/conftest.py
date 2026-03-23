import pytest
from selenium import webdriver
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from user import UserAPI


@pytest.fixture(scope="class", params=["firefox", "chrome"])
def driver(request):
    if request.param == "firefox":
        driver = webdriver.Firefox()
    else:
        driver = webdriver.Chrome()

    yield driver
    
    driver.quit()


@pytest.fixture(scope="session")
def register_user():
    user_api = UserAPI()
    registered_users = []  # Собираем всех пользователей, чтобы в конце теста их удалить
    
    def _register_user(name=None, email=None, password=None):
        if name is None:
            name = f"TestUser_{user_api.generate_random_string(8)}"
        if email is None:
            email = user_api.generate_random_email()
        if password is None:
            password = user_api.generate_random_password()
        
        result = user_api.register_user(name, email, password)
        
        if result.get("success"):
            registered_users.append({
                "access_token": result.get("accessToken"),
                "email": email
            })

            result["user"] = {
                "email": email,
                "password": password
            }
        
        return result
    
    yield _register_user
    
    for user_info in registered_users:
        try:
            user_api.delete_user(user_info["access_token"])
        except Exception as e:
            print(f"Failed to delete user {user_info['email']}: {e}")