from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import PortfolioUser


class RegisterForm(UserCreationForm):
    class Meta:
        model = PortfolioUser
        fields = ('username', 'email', 'password1', 'password2')


class LoginForm(AuthenticationForm):
    pass
