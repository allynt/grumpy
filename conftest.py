import pytest
from django.test import Client
from pytest_factoryboy import register

####################
# global factories #
####################

from grumpy.users.tests.factories import *

register(UserFactory)  # user & user_factory fixtures
register(UserProfileFactory)  # user_profile & user_profile_factory fixtures
register(AdminUserFactory, _name="admin_user")  # admin_user & admin_user_factory fixtures

####################
# autouse settings #
####################

from pytest_django import Settings

@pytest.fixture(autouse=True)
def use_fast_password_hasher(settings: Settings):
    settings.PASSWORD_HASHERS = [
        "django.contrib.auth.hashers.MD5PasswordHasher",
    ]

@pytest.fixture(autouse=True)
def use_locmem_email_backend(settings: Settings):
    settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"


@pytest.fixture(autouse=True)
def media_storage(settings: Settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path / "_media"
    return settings.MEDIA_ROOT

@pytest.fixture(autouse=True)
def _enamble_console_printing(capsys):
    # temporarily disable pytest's capturing of stdout/stderr
    # to allow console printing during tests

    def pytest_print(*args, **kwargs):
        with capsys.disabled():
            print(*args, **kwargs)

    pytest.print = pytest_print

###################
# testing clients #
###################

@pytest.fixture
def client():
    # return an unauthenticated client
    return Client()

@pytest.fixture
def auth_client(client: Client, user):
    # return a client w/ an auto-generated user logged in
    client.force_login(user)
    return client   

@pytest.fixture
def admin_client(client: Client, admin_user):
    # return a client w/ an auto-generated admin user logged in
    client.force_login(admin_user)
    return client