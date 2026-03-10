from django import forms
from myapp.models import User

class UserForm(forms.ModelForm):
    class Meta:
        model=User
        fields=('name','photo','email','password','mobile_number','date_of_birth')

        def __init__(self):
            super(UserForm, self).__init__(*args, **kwargs)
            for visible in self.visible_fields():
                visible.field.widget.attrs['class']= 'form-control'
