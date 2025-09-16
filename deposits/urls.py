# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.index, name='index'),  # Страница списка вкладов
# ]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),              # Страница списка вкладов
    path('detail/<int:id>/', views.detail, name='detail'),  # Детальная страница вклада
    path('cart/', views.cart, name='cart'),           # Страница корзины/заявки
]