from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage),
    path('index', views.homepage),
    path('product',views.productdata),
    path('contact',views.Contact),
    path('shoping-cart',views.Shopingcart),
    path('blog',views.Blog),
    path('about',views.About),
    path('signin',views.SignIn),
    path('signup/',views.SignUp),
    path('contactForm', views.sendData),
    path('jobapplication',views.applicationData),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
]  
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

