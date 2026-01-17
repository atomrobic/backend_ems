from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .serializer import EmployeeDetailSerializer, EmployeeSerializer, RegisterSerializer, UserSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializer import FormSerializer
from .models import Employee, Form



class RegisterAPIView(APIView):
    permission_classes = []  # AllowAny

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # Generate JWT tokens
        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "message": "User registered successfully",
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            },
            status=status.HTTP_201_CREATED
        )

class LoginAPIView(TokenObtainPairView):
    pass


from rest_framework.permissions import IsAuthenticated

from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

class ChangePasswordAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        email = request.data.get("email")
        old_password = request.data.get("old_password")
        new_password = request.data.get("new_password")

        # ✅ email check
        if user.email != email:
            return Response(
                {"error": "Email does not match logged in user"},
                status=400
            )

        # ✅ old password check
        if not user.check_password(old_password):
            return Response(
                {"error": "Old password incorrect"},
                status=400
            )

        user.set_password(new_password)
        user.save()

        return Response(
            {"message": "Password updated successfully"},
            status=200
        )



class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

class FormCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = FormSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user)
        return Response(serializer.data, status=201)

class FormListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        forms = Form.objects.all()
        serializer = FormSerializer(forms, many=True)
        return Response(serializer.data)

class FormDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, form_id):
        form = Form.objects.get(id=form_id)
        serializer = FormSerializer(form)
        return Response(serializer.data)

class EmployeeCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = EmployeeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(created_by=request.user)
        print(serializer.data)
        return Response(serializer.data, status=201)
    def get(self, request):
        forms = Form.objects.all()
        serializer = FormSerializer(forms, many=True)
        return Response(serializer.data)
class EmployeeUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        employee = Employee.objects.get(id=pk)
        serializer = EmployeeSerializer(employee, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
class EmployeeListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        employees = Employee.objects.all()

        # Global search
        search = request.query_params.get("search")
        if search:
            employees = employees.filter(data__icontains=search)

        # Allowed dynamic keys only
        allowed_keys = ["Name", "Email", "Phone"]  # match JSON keys exactly

        for key, value in request.query_params.items():
            if key in allowed_keys:
                employees = employees.filter(
                    **{f"data__{key}__icontains": value}
                )

        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)


class EmployeeDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        employee = Employee.objects.get(id=pk)
        serializer = EmployeeDetailSerializer(employee)
        return Response(serializer.data)
class EmployeeDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        Employee.objects.get(id=pk).delete()
        return Response({"message": "Employee deleted"})
