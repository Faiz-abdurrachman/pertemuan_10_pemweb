from django.urls import path
from . import views

# ---------------------------------------------------------------------
# [LANGKAH 6A] DAFTAR ROUTE URL APLIKASI BLOG
# ---------------------------------------------------------------------
urlpatterns = [
    path('', views.post_list, name='home'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('about/', views.about, name='about'),
]
