from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index_page'),
    path("post-detail/<str:id>",views.post_detail, name='single_post_details'),
    path("old_url", views.old_url, name="old_page_url"),
    path("new_url", views.new_url, name="new_page_url")
]
