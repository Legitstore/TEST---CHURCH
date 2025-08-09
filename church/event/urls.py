from django.urls import path
from .import views


urlpatterns = [
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('ministry', views.ministry, name='ministry'),
    path('media.center', views.media_center, name='media_center'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('dashboard.forms_view/', views.forms_view, name='forms_view'),
    path('dashboard.pastors/', views.pastors, name='pastors'),
    path('dashboard.notifications/', views.notifications, name='notifications'),
    path('dashboard.workers/', views.workers, name='workers'),
    path('dashboard.messages/', views.message_view, name='messages'),
    path('dashboard.members/', views.all_members, name='all_members'),
    path('dashboard.new-converts/', views.new_converts, name='new_converts'),
    path('contact', views.contact, name='contact'),
    path('giving/', views.online_giving, name='online_giving'),
    path('prayer.request', views.prayer_view, name='prayer_request'),


    path('carousel/edit/<int:pk>/', views.edit_carousel_item, name='edit_carousel_item'),
    path('post/edit/<int:pk>/', views.edit_post, name='edit_post'),
    path('series/edit/<int:pk>/', views.edit_series, name='edit_series'),
    path('audio/edit/<int:pk>/', views.edit_audio, name='edit_audio'),
    path('youtube/edit/<int:pk>/', views.edit_tube, name='edit_tube'),
    path('church.member/edit/<int:pk>/', views.edit_member, name='edit_member'),


    path('carousel/delete/<int:pk>/', views.delete_carousel_item, name='delete_carousel_item'),
    path('post/delete/<int:pk>/', views.delete_post, name='delete_post'),
    path('series/delete/<int:pk>/', views.delete_series, name='delete_series'),
    path('audio/delete/<int:pk>/', views.delete_audio, name='delete_audio'),
    path('youtube/delete/<int:pk>/', views.delete_tube, name='delete_tube'),
    path('church.member/delete/<int:pk>/', views.delete_member, name='delete_member'),
    path('dashboard.notifications/delete/<int:pk>/', views.delete_note, name='delete_note'),
    path('dashboard.messages/delete/<int:pk>/', views.delete_message, name='delete_message'),

    path('ajax/thread/<str:phone>/', views.thread_ajax_view, name='thread_ajax'),
    path('messages/mark-as-seen/<str:phone>/', views.mark_as_seen, name='mark_as_seen'),
    path('notification_read/mark-as-seen/<str:notification_id>/', views.mark_notification_read, name='mark_notification_read'),

    path('search', views.search, name='search'),
    path('autocomplete/', views.autocomplete, name='autocomplete'),

]
