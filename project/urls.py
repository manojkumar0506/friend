"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index_page,name='index'),
    path('project',views.project_page,name='project'),
    path('about',views.about_page,name='about'),
    path('product',views.product_page,name='product'),
    path('productdetail/<int:id>',views.productdetail_page,name='productdetail'),
    path('signup',views.signup_page,name='signup'),
    path('login',views.login_page,name='login'),
    path('start',views.start_page,name='start'),
    path('logout',views.logout_page,name='logout')
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

