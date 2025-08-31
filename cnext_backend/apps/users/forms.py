from django import forms
from django.core.exceptions import ValidationError
from users.models import User


class RegistrationForm(forms.ModelForm):
	"""
	Form for registering a new account.
	"""
	email = forms.EmailField(widget=forms.TextInput,label="Email")
	password1 = forms.CharField(widget=forms.PasswordInput,
								label="Password")
	def __init__(self, *args, **kwargs):
		super(RegistrationForm, self).__init__(*args, **kwargs)
		for field_name, field in self.fields.items():
			field.widget.attrs['class'] = 'form-control'


		self.fields['name'].required = True
		self.fields['email'].required = False
		self.fields['phone_number'].required = False
		self.fields['password1'].required = False

	class Meta:
		model = User
		fields = ['name', 'email', 'password1','phone_number']

	def clean(self):
		"""
		Verifies that the values are correct

		NOTE: Errors here will appear in ``non_field_errors()`` because it applies to more than one field.
		"""
		cleaned_data = self.cleaned_data
		if User.objects.filter(email=cleaned_data.get('email'), phone_number=cleaned_data.get('phone_number')).exists():
			raise ValidationError('Email and Phone Number already exists')

		if User.objects.filter(email=cleaned_data.get('email')).exists():
			raise ValidationError('Email Id already exists')

		return cleaned_data

	def save(self, commit=True):
		user = super(RegistrationForm, self).save(commit=False)
		user.set_password(self.cleaned_data['password1'])
		if commit:
			user.save()
		return user



class AuthenticationForm(forms.Form):
	"""
	Login form
	"""
	email = forms.EmailField(widget=forms.TextInput)
	password = forms.CharField(widget=forms.PasswordInput)

	class Meta:
		fields = ['email', 'password']

	def __init__(self, *args, **kwargs):
		super(AuthenticationForm, self).__init__(*args, **kwargs)

		self.fields['email'].required = False
		self.fields['password'].required = True


	def clean(self):
		"""
		Verifies that the values are correct

		NOTE: Errors here will appear in ``non_field_errors()`` because it applies to more than one field.
		"""
		cleaned_data = self.cleaned_data

		email = cleaned_data.get('email')

		if email and not User.objects.filter(email=email).exists():
			raise ValidationError('Email Id Does not exist')

		return cleaned_data


class UserForm(forms.ModelForm):

	class Meta:
		model = User
		fields = ['name', 'email', 'phone_number','about','image']

	def __init__(self, *args, **kwargs):
		super(UserForm, self).__init__(*args, **kwargs)
		for field_name, field in self.fields.items():
			field.widget.attrs['class'] = 'form-control'

		self.fields['about'].required = False
		self.fields['image'].required = False