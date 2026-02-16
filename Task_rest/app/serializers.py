from .models import Student
from rest_framework import serializers
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields=['id','name','age','course']
    def validate_age(self, value):
            if value <= 10:
                raise serializers.ValidationError("Age must be greater than 5")
            return value
