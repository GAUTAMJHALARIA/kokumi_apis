
import requests
import json

# Configuration
BASE_URL = "http://localhost:8000"
LOGIN_URL = f"{BASE_URL}/api/method/login"
USER_URL = f"{BASE_URL}/api/method/frappe.auth.get_logged_user"

# Credentials (update these)
USERNAME = "k.vishwakarma@katalystcs.com.au"
PASSWORD = "J1nd@by3n%" 

def test_login():
    session = requests.Session()
    
    print(f"Attempting login to {LOGIN_URL}...")
    try:
        response = session.post(LOGIN_URL, data={
            "usr": USERNAME,
            "pwd": PASSWORD
        })
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("Login Successful!")
            print("Cookies:", session.cookies.get_dict())
            
            # Verify by fetching user
            print("\nFetching Current User...")
            user_resp = session.get(USER_URL)
            print(f"User Response: {user_resp.status_code}")
            print(user_resp.json())
        elif response.status_code == 401:
            print("Server reached successfully! (401 Unauthorized)")
            print("This confirms the login endpoint is working.")
            print("Please update USERNAME and PASSWORD variables in this script with valid credentials.")
            print("Server Message:", response.json().get('message'))
        else:
            print(f"Login Failed with status {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print(f"Error: Could not connect to {BASE_URL}. Is the server running?")

if __name__ == "__main__":
    test_login()
