from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import CreateAPIView

from .permissions import IsTeamOwner, IsTeamAdmin

from .models import Team, TeamMember, Project, Task

from .serializers import (
    TeamSerializer,
    TeamMemberSerializer,
    ProjectSerializer,
    TaskSerializer,
    RegisterSerializer
)


class TeamViewSet(ModelViewSet):

    queryset = Team.objects.all()

    serializer_class = TeamSerializer

    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        serializer.save(owner=self.request.user)


class TeamMemberViewSet(ModelViewSet):

    queryset = TeamMember.objects.all()

    serializer_class = TeamMemberSerializer

    permission_classes = [
        IsAuthenticated,
        IsTeamAdmin
    ]


class ProjectViewSet(ModelViewSet):

    queryset = Project.objects.all()

    serializer_class = ProjectSerializer

    permission_classes = [IsAuthenticated]


class TaskViewSet(ModelViewSet):

    queryset = Task.objects.select_related(
        'project',
        'assigned_to'
    )

    serializer_class = TaskSerializer

    permission_classes = [IsAuthenticated]

    filterset_fields = ['status', 'priority']

    search_fields = ['title']

    ordering_fields = ['deadline']


class RegisterView(CreateAPIView):

    serializer_class = RegisterSerializer