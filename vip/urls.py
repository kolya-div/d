from django.urls import path
from .views import ele, sel, shel

urlpatterns = [
    path('ele/',ele),
    path('sel/',sel),
    path('shel/',shel)
]