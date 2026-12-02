import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.positive
@pytest.mark.django_db
@pytest.mark.parametrize(
    "username,email,phone",
    [
        ("test_user1", "test1@mail.com", "1234"),
        ("test_user2", "test2@mail.com", "4321"),
        ("test_user3", "test3@mail.com", "2143"),
    ],
)
def test_register(client, username, email, phone):
    url = reverse("accounts:register")
    data = {
        "username": username,
        "password1": "password123",
        "password2": "password123",
        "name": "тест0",
        "surname": "тест0",
        "patronymic": "тест0",
        "birth_date": "2000-01-01",
        "phone": phone,
        "email": email,
    }

    response = client.post(url, data)

    assert response.status_code == 302
    assert User.objects.filter(username=username).exists()
