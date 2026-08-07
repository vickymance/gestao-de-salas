from django.contrib.auth.forms import UserCreationForm


class CadastroForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields = ('username',)
