import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from requests.models import Tutorial, Review
from courses.models import Course

User = get_user_model()


@pytest.mark.django_db
@pytest.mark.parametrize("status,should_create", [
    pytest.param(Tutorial.StatusChoice.active, False, marks=pytest.mark.negative),
    pytest.param(Tutorial.StatusChoice.done,   True,  marks=pytest.mark.positive),
])
def test_review_depends_on_tutorial_status(client, status, should_create):
    user = User.objects.create_user(username='student1', password='password123')
    student = user.student
    course = Course.objects.create(code='A1')

    tutorial = Tutorial.objects.create(
        title='', course=course, student=student,
        status=status,
    )

    client.login(username='student1', password='password123')
    url = reverse('requests:review', args=[tutorial.id])
    client.post(url, {'value': 'отзыв'})

    assert Review.objects.filter(tutorial=tutorial).exists() is should_create