import pytest
from tasks.views import StatsView
from rest_framework.test import APIRequestFactory
from django.contrib.auth.models import User
from users.models import Profile

@pytest.mark.django_db
def test_stats_view():
    user = User.objects.create_user('prof', 'pass')
    Profile.objects.create(user=user, user_type='professor')
    factory = APIRequestFactory()
    request = factory.get('/api/stats/')
    request.user = user
    response = StatsView.as_view()(request)
    assert response.status_code == 200