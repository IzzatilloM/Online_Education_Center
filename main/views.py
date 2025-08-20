from  rest_framework.exceptions import ValidationError
from rest_framework.permissions import SAFE_METHODS
from rest_framework.generics import (
    ListAPIView, CreateAPIView,
    ListCreateAPIView,
    RetrieveAPIView, UpdateAPIView,
    RetrieveUpdateAPIView, DestroyAPIView,
    RetrieveDestroyAPIView,
    RetrieveUpdateDestroyAPIView
)

from .serializers import *
from .models import *

class ProfessionListCreateAPIView(ListCreateAPIView):
    queryset = Profession.objects.all()
    serializer_class = ProfessionSerializer

    def get_queryset(self):
        return self.queryset.filter(price__gt=600000)

    def perform_create(self, serializer):
        if serializer.validated_data['name'] == "Desktop":
            raise ValidationError("Bunday soha qo'shish mumkin emas!")
        serializer.save(price=675000)

class TeacherListCreateAPIView(ListCreateAPIView):
    queryset = Teacher.objects.all()

    def get_serializer_class(self):
        if self.request.method  in SAFE_METHODS:
            return TeacherSerializerSafe
        return TeacherPostSerializer

class ProfessionRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Profession.objects.all()
    serializer_class = ProfessionSerializer

    # def get_object(self):
    #     return self.queryset.get(pk=self.kwargs['pk'])

    def perform_update(self, serializer):
        # something
        serializer.save()

    def perform_destroy(self, instance):
        # something
        instance.delete()

class TeacherRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherPostSerializer

    # def get_object(self):
    #     return self.queryset.get(pk=self.kwargs['pk'])

    def perform_update(self, serializer):
        # something
        serializer.save()

    def perform_destroy(self, instance):
        # something
        instance.delete()

class GroupListCreateAPIView(ListCreateAPIView):
    queryset = Group.objects.all()

    def get_serializer_class(self):
        if self.request.method in SAFE_METHODS:
            return GroupSerializerSafe
        return GroupPostSerializer

class GroupRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Group.objects.all()
    serializer_class = GroupPostSerializer

    # def get_object(self):
    #     return self.queryset.get(pk=self.kwargs['pk'])

    def perform_update(self, serializer):
        # something
        serializer.save()

    def perform_destroy(self, instance):
        # something
        instance.delete()

class StudentListCreateAPIView(ListCreateAPIView):
    queryset = Student.objects.all()

    def get_serializer_class(self):
        if self.request.method in SAFE_METHODS:
            return StudentSerializerSafe
        return StudentPostSerializer

class StudentRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentPostSerializer

    # def get_object(self):
    #     return self.queryset.get(pk=self.kwargs['pk'])

    def perform_update(self, serializer):
        # something
        serializer.save()

    def perform_destroy(self, instance):
        # something
        instance.delete()

class PaymentListCreateAPIView(ListCreateAPIView):
    queryset = Payment.objects.all()

    def get_serializer_class(self):
        if self.request.method in SAFE_METHODS:
            return PaymentSerializerSafe
        return PaymentPostSerializer

class PaymentRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentPostSerializer

    # def get_object(self):
    #     return self.queryset.get(pk=self.kwargs['pk'])

    def perform_update(self, serializer):
        # something
        serializer.save()

    def perform_destroy(self, instance):
        # something
        instance.delete()