from django.urls import path
from .views import signup_view,signin_view,signout_view,profile_view,forgot_password

urlpatterns = [
    path('signup/',signup_view, name='signup'),
    path('signin/',signin_view, name='signin'),
    path('signout/',signout_view, name='signout'),
    path("forgot-password/",forgot_password,name="forgot_password"),
    path('profile/',profile_view, name='profile'),
]
