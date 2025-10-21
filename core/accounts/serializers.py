

from .models import User
from rest_framework import serializers


# Custom serializer for user profile
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email', 'profile_picture', 'phone_number', 'date_of_birth', 'my_referral_code', 'is_email_verified', 'date_joined')
        read_only_fields = ('username', 'email', 'date_joined', 'is_email_verified','my_referral_code', 'is_active',)


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    first_name = serializers.CharField(write_only=True)
    last_name = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('first_name','last_name', 'email', 'password')

    def create(self, validated_data):
        import random
        first_name = validated_data.get('first_name', '')
        last_name = validated_data.get('last_name', '')


        # Generate a random 6-digit integer
        rand_int = random.randint(100000, 999999)
        base_username = f"{first_name.lower()}_{str(rand_int)}"

        # Ensure username is unique
        while User.objects.filter(username=base_username).exists():
            rand_int = random.randint(100000, 999999)
            base_username = f"{first_name.lower()}_{str(rand_int)}"
        user = User(
            username=base_username,
            email=validated_data['email'],
            first_name=first_name,
            last_name=last_name,
            my_referral_code=base_username,

        )
        user.set_password(validated_data['password'])
        user.save()
        return user