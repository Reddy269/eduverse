from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('onboarding/',views.onboarding,name='onboarding'),
    path('draft/',views.draft_view,name='draft'),
    path("draft/<int:course_id>/", views.draft_view,name="draft"),
    path("profile/", views.profile,name="profile"),
    path("courses/", views.courses,name="courses"),

]