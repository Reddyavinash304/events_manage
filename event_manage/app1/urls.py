from django.urls import path
from . import views

app_name = 'app1'

urlpatterns = [
    path('', views.home, name='home'),
    path('events/', views.eventlist, name='eventlist'),

    # Event detail
    path('events/<int:event_id>/', views.eventdetail, name='eventdetail'),

    # Event booking
    path('events/<int:event_id>/book/', views.book_event, name='book_event'),

    # Search
    path('search/', views.search_events, name='search_events'),

    # Events by category
    path('category/<int:category_id>/events/', views.eventsbycategory, name='eventsbycategory'),

    # Become host
    path('become-host/', views.become_host, name='become_host'),

    # Signup/Login/Logout
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Booking success page
    path('booking-success/', views.booking_success, name='success_page'),
]
