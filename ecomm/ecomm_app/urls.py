from django.urls import path
from ecomm_app import views
from ecomm_app.views import SimpleView
from django.conf.urls.static import static
from ecomm import settings

urlpatterns = [
    path('about', views.about),
    # path('', views.home),
    path('edit/<rid>', views.edit),
    path('addition/<x1>/<x2>', views.addition),
    path('class', SimpleView.as_view()),
    path('hello', views.hello),
    path('', views.index),
    path('pdetails/<pid>', views.product_details),
    path('register', views.register),
    path('login', views.user_login),
    path('logout', views.user_logout),
    path('catfilter/<cv>', views.catfilter),
    path('sort/<sv>', views.sort),
    path('range', views.range),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)