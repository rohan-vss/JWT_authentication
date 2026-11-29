from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated , IsAdminUser
from .permissions import IsStaffOrReadOnly , IsOwnerOrStaff
from .models import Employee
from .permissions import IsOwnerOrStaff
from django.shortcuts import get_object_or_404






class EmployeeView(APIView):

    permission_classes = [IsAuthenticated, IsOwnerOrStaff]

    # Helper method
    def get_employee(self, request, pk):
        employee = get_object_or_404(Employee, id=pk)

        self.check_object_permissions(request, employee)

        return employee

    # GET method
    def get(self, request, pk=None):

        # Fetch all employees
        if pk is None:

            if request.user.is_staff:
                employees = Employee.objects.all()
            else:
                employees = Employee.objects.filter(owner=request.user)

            data = [
                {
                    "id": emp.id,
                    "name": emp.name,
                    "owner": emp.owner.username
                }
                for emp in employees
            ]

            return Response(data)

        # Fetch a single employee
        employee = self.get_employee(request, pk)

        return Response({
            "id": employee.id,
            "name": employee.name,
            "owner": employee.owner.username
        })

    # DELETE method
    def delete(self, request, pk):
        employee = self.get_employee(request, pk)

        employee.delete()

        return Response({
            "message": "Employee deleted successfully"
        })

class Authenticatedview(APIView):

    permission_classes = [IsAuthenticated]
    def get(self,request):
        return Response({
            "message":"You are authenticated",
        })

class Adminview(APIView):
     permission_classes = [IsAdminUser]
     def get(self,request):
             return Response({
                 "message":"Welcome Admin",
             })