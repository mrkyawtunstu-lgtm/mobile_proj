"""
URL configuration for mobile_project project.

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
from django.conf import settings
from django.conf.urls.static import static
from mobile_app import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.shop,name='shop'),
    path('users/shop/category/<int:category_id>/',views.shop,name='shop_by_category'),
    path('users/product_detail/<int:pk>',views.product_detail,name='product_detail'),

    path('users/addtocart/',views.AddToCart_page,name='addtocart'),
    path('create_cart/<int:product_id>/',views.add_to_cart,name='create_cart'),
    path('cart/increase/<int:pk>/',views.increase_quantity,name='increase_quantity'),
    path('cart/decrease/<int:pk>/',views.decrease_quantity,name='decrease_quantity'),
    
    path('post/activate/<int:pk>/',views.Activate_Status,name='PostActivate'),
    path('post/deactivate/<int:pk>/',views.Deactivate_Status,name='PostDeactivate'),

    path('dashboard/product_list/',views.product_list,name='product_list'),
    path('dashboard/product_create/',views.product_create,name='product_create'),
    path('product_update/<int:pk>/',views.product_update,name='product_update'),
    path('product_delete/<int:pk>/',views.product_delete,name='product_delete'),
    
    path('dashboard/category_list/',views.category_list,name='category_list'),
    path('dashboard/category_create/',views.category_create,name='category_create'),
    path('category_update/<int:pk>/',views.category_update,name='category_update'),
    path('category_delete/<int:pk>/',views.category_delete,name='category_delete'),

    path('users/login/',views.Login,name='login'),
    path('logout/',views.Logout,name = 'logout'),
    path('users/register/',views.register,name='register'),
    path('users/change_password',views.ChangePassword,name='ChangePassword'),
    path('users/email_confirmation',views.EmailConfirmation,name='email_confirmation'),
    path('otp/<int:otp_id>/', views.OTPVerify, name='otp_verify'),
    path('reset-password/<int:otp_id>/', views.ResetPassword, name='reset_password'),

    path('search/',views.Search,name='search'),


    
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)+static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
