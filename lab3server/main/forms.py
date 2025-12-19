from django import forms
 

class Termform(forms.Form):
    start = forms.IntegerField()
    end = forms.IntegerField()

class Minmarkform(forms.Form):
    minmark = forms.IntegerField()