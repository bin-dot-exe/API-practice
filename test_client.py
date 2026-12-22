import pytest
import requests 
from client import getUser, getUserName, getUserEmail

def test_get_user_returns_data():
    user = getUser(1)
    assert user["id"] == 1
    assert "name" in user

def test_get_user_name_is_text():
    assert isinstance(getUserName(1),str)

def test_unknown_user_raises():
    with pytest.raises(requests.HTTPError):
        getUser(9999)

def test_get_user_email_has_at_sign():
    email = getUserEmail(1)
    assert isinstance(email,str)
    assert "@" in email

    