from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import Event, EventCategory, EventBooking
from .models import UserProfile
from .forms import HostForm
from .forms import EventBookingForm

# ---------------- Existing Event Views ----------------
def home(request):
    # Do NOT log out authenticated users
    categories = EventCategory.objects.all()
    keywords = [cat.name.lower() for cat in categories]  # dynamic keywords

    return render(request, 'home.html', {
        'categories': categories,
        'keywords': keywords
    })


def eventlist(request):
    from .models import Event
    search_query = request.GET.get('q', '').lower()
    categories = EventCategory.objects.all()
    valid_keywords = [cat.name.lower() for cat in categories]

    if search_query:
        if search_query in valid_keywords:
            events = Event.objects.filter(category__name__iexact=search_query)
        else:
            events = []  # no results if keyword invalid
            message = "Item not exists"
            return render(request, 'eventlist.html', {'events': events, 'message': message})
    else:
        events = Event.objects.all()

    return render(request, 'eventlist.html', {'events': events})

# ---------------- Event Detail ----------------
def eventdetail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'eventdetail.html', {'event': event})



def search_events(request):
    query = request.GET.get('q', '')  # Get search query
    events = Event.objects.none()

    if query:
        # Simple search: check if query is in title, location or description
        events = Event.objects.filter(
            Q(title__icontains=query) | 
            Q(location__icontains=query) |
            Q(description__icontains=query)
        )
    
    return render(request, 'search_results.html', {'events': events, 'query': query})

@login_required(login_url='app1:login')
def book_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        form = EventBookingForm(request.POST)
        if form.is_valid():
            EventBooking.objects.create(
                event=event,
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                guests=form.cleaned_data['guests']
            )
            return redirect('app1:success_page')
    else:
        form = EventBookingForm()

    return render(request, 'book_event.html', {'form': form, 'event': event})



def booking_success(request):
    return render(request, 'booking_success.html')

# Login view with "next" redirection
def login_view(request):
    next_url = request.GET.get('next', '')  # Capture ?next=... from URL

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        next_url = request.POST.get('next', '')  # Get next page from hidden input

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            print("User logged in:", user.username, user.email)
            # Redirect to next page if available, else to home
            if next_url:
                return redirect(next_url)
            return redirect('app1:home')
        else:
            messages.error(request, "Invalid username or password.")
            return render(request, 'login.html', {'next': next_url})
    
    # GET request — render login form
    return render(request, 'login.html', {'next': next_url})


def eventsbycategory(request, category_id):
    category = get_object_or_404(EventCategory, id=category_id)
    events = Event.objects.filter(category=category)
    return render(request, 'eventlist.html', {'category': category, 'events': events})

# ---------------- User Signup ----------------
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('app1:signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('app1:signup')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        # --- Print data in backend console ---
        print("New user signed up:")
        print("Username:", user.username)
        print("Email:", user.email)

        messages.success(request, "Account created! Please log in.")
        return redirect('app1:login')

    return render(request, 'signup.html')



# ---------------- User Login ----------------
# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)
#         if user:
#             login(request, user)

#             # --- Print login info in backend console ---
#             print("User logged in:")
#             print("Username:", user.username)
#             print("Email:", user.email)

#             return redirect('app1:home')
#         else:
#             messages.error(request, "Invalid username or password.")
#             return redirect('app1:login')

#     return render(request, 'login.html')



# ---------------- Logout ----------------
def logout_view(request):
    logout(request)
    return redirect('app1:home')


@login_required(login_url='app1:login')
def become_host(request):
    if request.method == 'POST':
        form = HostForm(request.POST)
        if form.is_valid():
            # You can save this data to a model or send an email later
            messages.success(request, "You have successfully applied to become a host!")
            return redirect('app1:home')
    else:
        form = HostForm()

    return render(request, 'become_host.html', {'form': form})

def all_users(request):
    users = User.objects.all()
    for user in users:
        print(user.username, user.email)
    return render(request, 'home.html')  # or any template

