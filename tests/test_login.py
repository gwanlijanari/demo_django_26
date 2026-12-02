import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.django_db
@pytest.mark.parametrize("password,expected_status,should_auth", [
    pytest.param("StrongP@ssw0rd123", 302, True,  marks=pytest.mark.positive),
    pytest.param("wrong_password",    200, False, marks=pytest.mark.negative),
])
def test_login(client, password, expected_status, should_auth):
    User.objects.create_user(username='login_user', password='password123')

    url = reverse('accounts:login')
    response = client.post(url, {'username': 'login_user', 'password': password})

    assert response.status_code == expected_status
    assert response.wsgi_request.user.is_authenticated is should_auth