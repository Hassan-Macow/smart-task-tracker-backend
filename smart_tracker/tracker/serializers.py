from django.utils.timezone import now

from django.contrib.auth.models import User

from rest_framework import serializers

from .models import Team, TeamMember, Project, Task

from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
    )

    password2 = serializers.CharField(
        write_only=True,
        required=True
    )

    class Meta:
        model = User

        fields = [
            'username',
            'password',
            'password2'
        ]

    def validate(self, data):

        if data['password'] != data['password2']:

            raise serializers.ValidationError(
                "Passwords do not match."
            )

        return data

    def create(self, validated_data):

        validated_data.pop('password2')

        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )

        return user

class TeamSerializer(serializers.ModelSerializer):

    owner = serializers.ReadOnlyField(
        source='owner.username'
    )

    class Meta:
        model = Team
        fields = '__all__'


class TeamMemberSerializer(serializers.ModelSerializer):

    class Meta:
        model = TeamMember
        fields = '__all__'


class ProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id', 'username']


class ProjectMiniSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = ['id', 'title']

class TaskSerializer(serializers.ModelSerializer):

    project = ProjectMiniSerializer(read_only=True)

    assigned_to = UserSerializer(read_only=True)

    class Meta:
        model = Task
        fields = '__all__'

    def validate(self, data):

        assigned_user = data.get('assigned_to')

        project = data.get('project')

        deadline = data.get('deadline')

        if assigned_user and project:

            is_member = TeamMember.objects.filter(
                team=project.team,
                user=assigned_user
            ).exists()

            if not is_member:
                raise serializers.ValidationError(
                    "Assigned user is not a member of this team."
                )

        if deadline and deadline < now():

            raise serializers.ValidationError(
                "Deadline cannot be in the past."
            )

        return data