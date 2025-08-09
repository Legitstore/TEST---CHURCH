
from django import forms
from .models import *
from django.forms.widgets import ClearableFileInput
from django_ckeditor_5.fields import CKEditor5Widget
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



# Custom widget class
class CustomClearableFileInput(ClearableFileInput):
    template_name = 'widgets/custom_clearable_file_input.html'


# Form using the custom widget
class CarouselItemForm(forms.ModelForm):
    text1 = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary', 'placeholder': 'First content'}), required=True)
    text2 = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary','placeholder': 'Second content'}), required=True)
    media = forms.FileField(widget=CustomClearableFileInput(attrs={'class': 'form-control border-secondary'}),required=True)

    class Meta:
        model = CarouselItem
        fields = '__all__'

class AboutPostForm(forms.ModelForm):
    content = CKEditor5Widget(config_name='extends'),
    pastor_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary', 'placeholder': 'Full Name of Resident Pastor'}),required=True)
    
    class Meta:
        model = AboutPost
        fields = ('content', 'pastor_name', )



class SermonSeriesForm(forms.ModelForm):
    title = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control border-secondary',
            'placeholder': 'Sermon Series Title'
        }),
        required=True
    )

    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control border-secondary'
        }),
        required=True
    )

    image = forms.ImageField(
        widget=CustomClearableFileInput(attrs={
            'class': 'form-control border-secondary'
        }),
        required=True
    )

    class Meta:
        model = SermonSeries
        fields = ['title', 'date', 'image']


class AudioSermonForm(forms.ModelForm):
    series = forms.ModelChoiceField(
        queryset=SermonSeries.objects.all().order_by('-date'),
        widget=forms.Select(attrs={'class': 'form-select border-secondary'}),
        label="Sermon Series"
    )

    title = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control border-secondary',
            'placeholder': 'Audio Title'
        }),
        required=True
    )

    audio = forms.FileField(
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control border-secondary'
        }),
        required=True
    )

    pastor_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control border-secondary',
            'placeholder': 'Preacher\'s Name'
        }),
        required=True
    )

    part = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control border-secondary',
            'placeholder': 'Part of the Sermon (e.g., Pt 1A, Pt 2A)'
        }),
        required=True
    )

    class Meta:
        model = AudioSermon
        fields = ('series', 'title', 'audio', 'pastor_name', 'part')



class VideoSermonForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary', 'placeholder': 'Youtube Title'}),  required=True)

    watch_link = forms.CharField(widget=forms.URLInput(attrs={'class': 'form-control border-secondary', 'placeholder': 'Youtube watch link'}), required=False)

    video = forms.FileField(widget=CustomClearableFileInput(attrs={'class': 'form-control border-secondary'}), required=True)
    
    class Meta:
        model = TubeVideoSermon
        fields = ['title', 'video', 'watch_link']




class ChurchMemberForm(forms.ModelForm):
    first_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary','placeholder': 'First Name'}), required=False)

    last_name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary',  'placeholder': 'Last Name'}), required=False)
    
    title = forms.ChoiceField(choices=TITLE_CHOICES,widget=forms.Select(attrs={'class': 'form-select order-secondary', 'placeholder': 'Gender'}), required=True)

    gender = forms.ChoiceField(choices=GENDER_CHOICES,widget=forms.Select(attrs={'class': 'form-select border-secondary', 'placeholder': 'Gender'}), required=True)

    image = forms.ImageField(widget=CustomClearableFileInput(attrs={'class': 'form-control border-secondary'}), required=False)

    phone = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control border-secondary', 'placeholder': '07028123456'}), required=False)    

    is_worker = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class': 'form-check-input  border-secondary'}), required=False)

    position = forms.ChoiceField(choices=WORKER_POSITIONS,widget=forms.Select(attrs={'class': 'form-select border-secondary', 'placeholder': 'Position'}), required=False)

    class Meta:
        model = ChurchMember
        fields = ['first_name', 'last_name', 'title', 'gender', 'image', 'phone', 'is_worker', 'position']




class ContactForm(forms.ModelForm):
    title = forms.ChoiceField(label='', choices=CONTACT_CHOICES, widget=forms.Select(attrs={'class': 'form-select p-3', 'placeholder': 'Title'}),)
    name = forms.CharField(label='', widget=forms.TextInput(attrs={'class': 'form-control p-3', 'placeholder': 'Full Name'}),)
    gender = forms.ChoiceField(label='', choices=GENDER_CHOICES, widget=forms.Select(attrs={'class': 'form-select p-3', 'placeholder': 'Title'}),)
    email = forms.EmailField(label='', widget=forms.EmailInput(attrs={'class': 'form-control p-3', 'placeholder': 'Email Address'}),)
    phone = forms.CharField(label='', widget=forms.TextInput(attrs={'class': 'form-control p-3', 'placeholder': 'Tel Number'}),)
    region = forms.CharField(label='', widget=forms.Select(attrs={'class': 'form-select p-3 country', 'placeholder': 'Nigeria', 'id':'validationCustom04'}),)
    state = forms.CharField(label='', widget=forms.TextInput(attrs={'class': 'form-control p-3', 'placeholder': 'State / Province'}),)
    city = forms.CharField(label='', widget=forms.TextInput(attrs={'class': 'form-control p-3', 'placeholder': 'Town / City'}),)
    subject = forms.CharField(label='', widget=forms.TextInput(attrs={'class': 'form-control p-3', 'placeholder': 'Subject'}),)
    content = forms.CharField(label='', widget=forms.Textarea(attrs={'class': 'form-control p-3', 'placeholder': 'Write your message here...', 'rows': '5'}),)

    class Meta:
        model = Contact
        fields = ['title', 'name', 'gender', 'email', 'phone', 'region', 'state', 'city', 'subject', 'content']



class PrayerRequestForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control input_box', 'placeholder': 'Type your answer here...', 'id': 'nameInput'}), required=True)
    content = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control input_box swipe_textarea', 'placeholder': 'Type your answer here...', 'id': 'nameInput', 'rows': 1}), required=True)
    # phone = forms.CharField(widget=forms.NumberInput(attrs={'class': 'form-control input_box', 'placeholder': '+234 (0) 7031234567'}), required=True)
    phone = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control input_box',
            'placeholder': '+234 (0) 7031234567',
            'inputmode': 'numeric',    # shows number keypad on mobile
            'pattern': '[0-9]+'        # restricts to digits
        }),
        required=True
    )

    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control input_box', 'placeholder': 'name@example.com'}), required=True)
    location = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control input_box', 'placeholder': 'Type your answer here... State, City, Country'}), required=True)

    class Meta:
        model = PrayerRequest
        fields = ['name', 'content', 'phone', 'email', 'location']
    
    

