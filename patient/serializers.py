from rest_framework import serializers
from .models import Patient
from django.contrib.auth.models import User
class PatientSerializers(serializers.ModelSerializer):
    user = serializers.StringRelatedField(many=False)

    class Meta:
        model = Patient
        fields = '__all__'


class RegistrationSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True, required=True)  # Mark as write-only

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password', 'confirm_password']
        extra_kwargs = {
            'password': {'write_only': True},  # Ensure password is write-only
        }

    def save(self, **kwargs):  # Indentation fixed
        username = self.validated_data['username']
        first_name = self.validated_data['first_name']
        last_name = self.validated_data['last_name']
        email = self.validated_data['email']
        password = self.validated_data['password']
        confirm_password = self.validated_data['confirm_password']

        # Check if passwords match
        if password != confirm_password:
            raise serializers.ValidationError({'password': "Passwords do not match."})

        # Check if email is already registered
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({'email': "This email is already registered."})

        # Create account instance and set password
        account = User(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        account.set_password(password)
        account.is_active = False  # Hash the password
        account.save()  # Save the account to the database
        return account

class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(required=True)
