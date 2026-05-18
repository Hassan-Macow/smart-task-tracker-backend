from django.urls import path

from rest_framework.routers import DefaultRouter

from .views import (
    TeamViewSet,
    TeamMemberViewSet,
    ProjectViewSet,
    TaskViewSet,
    RegisterView
)

router = DefaultRouter()

router.register(r'teams', TeamViewSet)
router.register(r'team-members', TeamMemberViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'tasks', TaskViewSet)

urlpatterns = [
    path('auth/register/', RegisterView.as_view()),
]

urlpatterns += router.urls