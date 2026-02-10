from django.urls import path
from . import views

urlpatterns=[
    path('' , views.index,name='index'),
    path('signup/',views.signup , name='signup'),
    path('login/',views.signin,name='login'),
    path('logout/',views.logout_view , name='logout'),
    path('listing/',views.list_items,name='listing'),
    path('listing/<str:item_name>',views.item_details, name='item_details')
]