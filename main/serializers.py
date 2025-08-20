from rest_framework import serializers
from .models import *

class ProfessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profession
        fields = '__all__'

class TeacherSerializerSafe(serializers.ModelSerializer):
    profession = serializers.CharField(source='profession.name', read_only=True)
    class Meta:
        model = Teacher
        fields = '__all__'

class TeacherPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class GroupSerializerSafe(serializers.ModelSerializer):
    teacher = serializers.CharField(source='teacher.name',read_only=True)
    class Meta:
        model = Group
        fields = '__all__'

class GroupPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = '__all__'

class StudentSerializerSafe(serializers.ModelSerializer):
    groups = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='name'
    )
    class Meta:
        model = Student
        fields = '__all__'

class StudentPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class PaymentSerializerSafe(serializers.ModelSerializer):
    student = serializers.CharField(source='student.name', read_only=True)
    group = serializers.CharField(source='group.name', read_only=True)
    class Meta:
        model = Payment
        fields = '__all__'

class PaymentPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'


