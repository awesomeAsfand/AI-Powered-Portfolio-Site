from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('contact/', views.contact, name='contact'),
    path('askai/', views.askai, name='ask_ai'),
    path('Implementing-Pagination-with-Django/<int:pk>/', views.article_detail, name='Implementing-Pagination-with-Django'),


    # path('<int:pk>/show-more/', views.show_more, name='show-more'),
    # path('<int:pk>/show-less/', views.show_less, name='show-less'),
    # path("generate_story/", views.generate_story_from_words, name='story'),
]




