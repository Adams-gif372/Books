from django.urls import path
from. import views
urlpatterns=[
    path('',views.home,name="home"),
    path('index/',views.index,name="index"),
    path('add/',views.create_library,name="add"),
    path('update/<int:id>/',views.update_library,name="update"),
    path('delete/<int:id>/',views.delete_library,name="delete"),
    path('register/',views.register_user,name="register"),
    path('login/',views.login_user,name="login"),
    path('logout/',views.logout_user,name="logout"),
    path('user_dashboard',views.user_dashboard,name="user_dashboard"),
]