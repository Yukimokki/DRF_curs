from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.serializers import ModelSerializer

from users.models import User


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Adding user tokens
        token['username'] = user.username
        token['email'] = user.email

        return token

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"

