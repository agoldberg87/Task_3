import requests
import allure
import random
import string
from data import Locators


class UserAPI:

    def __init__(self):
        self.base_url = Locators.BASE_URL
        self.headers = {
            'Content-Type': 'application/json'
        }

    def generate_random_string(self, length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))

    def generate_random_email(self):
        username = self.generate_random_string(8)
        domain = self.generate_random_string(6)
        return f"{username}@{domain}.com"

    def generate_random_password(self, length=12):
        characters = string.ascii_letters + string.digits + string.punctuation
        return ''.join(random.choice(characters) for i in range(length))
    
    @allure.step('Создание пользователя через API')
    def register_user(self, name, email, password):

        url = f"{self.base_url}/api/auth/register"
        payload = {
            "name": name,
            "email": email,
            "password": password
        }
        
        response = requests.post(url, json=payload, headers=self.headers)
        
        return response.json()
    
    def login_user(self, email, password):

        url = f"{self.base_url}/api/auth/login"
        payload = {
            "email": email,
            "password": password
        }
        
        response = requests.post(url, json=payload, headers=self.headers)
        
        return response.json()
    
    def delete_user(self, access_token):

        url = f"{self.base_url}/api/auth/user"
        headers = self.headers.copy()
        headers["Authorization"] = access_token
        
        response = requests.delete(url, headers=headers)
        
        return response.json()
    
    def get_user_info(self, access_token):

        url = f"{self.base_url}/api/auth/user"
        headers = self.headers.copy()
        headers["Authorization"] = access_token
        
        response = requests.get(url, headers=headers)
        
        return response.json()
    
    def update_user_info(self, access_token, name=None, email=None, password=None):

        url = f"{self.base_url}/api/auth/user"
        headers = self.headers.copy()
        headers["Authorization"] = access_token
        
        payload = {}
        if name is not None:
            payload["name"] = name
        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        
        response = requests.patch(url, json=payload, headers=headers)
        
        return response.json()