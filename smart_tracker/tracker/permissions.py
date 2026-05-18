from rest_framework.permissions import BasePermission

from .models import TeamMember
class IsTeamOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        return obj.owner == request.user

class IsTeamAdmin(BasePermission):

    def has_permission(self, request, view):

        team_id = request.data.get('team')

        if not team_id:
            return False

        is_admin = TeamMember.objects.filter(
            team_id=team_id,
            user=request.user,
            role='ADMIN'
        ).exists()

        return is_admin