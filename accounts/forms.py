from django.contrib.auth.forms import UserCreationForm
from .models import User

# 2. Registration form
class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["username", "email", "phone"]