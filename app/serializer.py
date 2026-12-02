from rest_framework import serializers

from . models import Designation,Department

class DepartmentSerializer(serializers.ModelSerializer):

    class Meta :

        model = Department

        fields = '__all__'

class DesignationSerializer(serializers.ModelSerializer):

    class Meta :

        model = Designation

        fields = '__all__'


class DepartmentField(serializers.PrimaryKeyRelatedField):

    def get_attribute(self, instance):

        return getattr(instance,self.source_attrs[0])

    def to_representation(self, value):

        return DepartmentSerializer(value).data

class DesignationField(serializers.PrimaryKeyRelatedField):

    def get_attribute(self, instance):

        return getattr(instance,self.source_attrs[0])

    def to_representation(self, value):

        return DesignationSerializer(value).data



class CarSerializer(serializers.ModelSerializer):

    department = DepartmentField(queryset=Department.objects.all())

    Designation = DesignationField(queryset=Department.objects.all())

    

   

    