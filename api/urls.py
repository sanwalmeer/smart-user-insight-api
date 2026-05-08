from django.urls import path
from .views import login_page, signup_user, login_user, user_insight

urlpatterns = [
    path('login-page/', login_page),
    path('signup/', signup_user),
    path('login/', login_user),
    path('insight/', user_insight),
]