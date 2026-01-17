from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Form, FormField, Employee
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"]
        )
        return user
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"]
        )
        return user

from .models import Profile

class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Profile
        fields = "__all__"

class FormFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = FormField
        fields = [
            "id",
            "label",
            "field_type",
            "required",
            "order"
        ]

class FormSerializer(serializers.ModelSerializer):
    fields = FormFieldSerializer(many=True)

    class Meta:
        model = Form
        fields = [
            "id",
            "name",
            "description",
            "fields"
        ]

    def create(self, validated_data):
        fields_data = validated_data.pop("fields")
        form = Form.objects.create(**validated_data)

        for field in fields_data:
            FormField.objects.create(form=form, **field)

        return form

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            "id",
            "form",
            "data",
            "created_at"
        ]
class EmployeeDetailSerializer(serializers.ModelSerializer):
    form = FormSerializer(read_only=True)

    class Meta:
        model = Employee
        fields = "__all__"
