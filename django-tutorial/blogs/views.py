from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse

# Create your views here.

# index page 
def index(req):
    return HttpResponse('done in index page..')

# post detail page
def post_detail(req,id):
    return HttpResponse(f"Post detail displayed... {id}-post page")

# redirecting old url to new url 
def old_url(req):
    return redirect(reverse("new_page_url"))

def new_url(req):
    return HttpResponse("You are viewing at new page url")