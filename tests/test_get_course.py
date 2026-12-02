import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from requests.models import Tutorial
from courses.models import Course

User = get_user_model()


@pytest.mark.positive
@pytest.mark.django_db
@pytest.mark.parametrize("course_code,payment_method", [
    ("A1", Tutorial.PaymentChoices.cash),
    ("A2", Tutorial.PaymentChoices.cash),
])
def test_enroll_in_course(client, course_code, payment_method):
    user = User.objects.create_user(username='student1', password='password123')
    student = user.student
    course = Course.objects.create(code=course_code)

    client.login(username='student1', password='password123')

    url = reverse('requests:create')
    data = {
        'title': 'тест курс',
        'course': course.id,
        'payment_method': payment_method,
    }
    response = client.post(url, data)

    assert response.status_code == 302
    assert Tutorial.objects.filter(student=student, course=course).exists()

    tutorial = Tutorial.objects.get(student=student, course=course)
    assert tutorial.status == Tutorial.StatusChoice.new