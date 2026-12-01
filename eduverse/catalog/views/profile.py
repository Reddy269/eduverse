from django.shortcuts import render
from django.http import HttpResponse


def profile(request):
    user_id = request.session.get('user_id')
    if request.method == 'POST':
        # should deal with stuff like change name , username , password ...
        pass
    return HttpResponse(f"{user_id}'s profile page")