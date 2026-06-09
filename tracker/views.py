from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

# Sample data - static matatu information
MATATU_DATA = {
    1: {
        'id': 1,
        'name': 'Super Metro - Rongai',
        'sacco': 'Super Metro',
        'route': 'Rongai to CBD',
        'current_location': 'Near Kencom',
        'next_stop': 'Railways Bus Stop',
        'estimated_time': '5 minutes',
        'status': 'Active',
        'color': 'Blue & White',
        'capacity': 33,
        'fare': 'KES 100',
        'frequency': 'Every 10 minutes',
        'stops': ['Rongai', 'Ngong Road', 'Upper Hill', 'CBD']
    },
    2: {
        'id': 2,
        'name': 'City Shuttle - Juja',
        'sacco': 'City Shuttle',
        'route': 'Juja to CBD',
        'current_location': 'Thika Road',
        'next_stop': 'Muthaiga',
        'estimated_time': '15 minutes',
        'status': 'Active',
        'color': 'Green',
        'capacity': 33,
        'fare': 'KES 120',
        'frequency': 'Every 15 minutes',
        'stops': ['Juja', 'Thika Road', 'Roasters', 'Muthaiga', 'CBD']
    },
    3: {
        'id': 3,
        'name': 'KBS - Ngong Road',
        'sacco': 'KBS',
        'route': 'Ngong to CBD',
        'current_location': 'Ngong Town',
        'next_stop': 'Karen',
        'estimated_time': '25 minutes',
        'status': 'Active',
        'color': 'Yellow',
        'capacity': 50,
        'fare': 'KES 80',
        'frequency': 'Every 20 minutes',
        'stops': ['Ngong', 'Karen', 'Hardy', 'CBD']
    },
    4: {
        'id': 4,
        'name': 'EMBE - Embakasi',
        'sacco': 'EMBE Sacco',
        'route': 'Embakasi to CBD',
        'current_location': 'City Stadium',
        'next_stop': 'Muthurwa',
        'estimated_time': '8 minutes',
        'status': 'Active',
        'color': 'Blue & Silver',
        'capacity': 33,
        'fare': 'KES 60',
        'frequency': 'Every 8 minutes',
        'stops': ['Embakasi', 'Donholm', 'City Stadium', 'CBD']
    },
    5: {
        'id': 5,
        'name': 'Citi Hoppa - Kawangware',
        'sacco': 'Citi Hoppa',
        'route': 'Kawangware to CBD',
        'current_location': 'Westlands',
        'next_stop': 'Museum',
        'estimated_time': '12 minutes',
        'status': 'Active',
        'color': 'White & Red',
        'capacity': 33,
        'fare': 'KES 70',
        'frequency': 'Every 12 minutes',
        'stops': ['Kawangware', 'Westlands', 'Museum', 'CBD']
    }
}

# Simple booking storage (in real app, this would be a database)
BOOKINGS = []
booking_counter = 1

def home(request):
    context = {
        'total_matatus': len(MATATU_DATA),
        'saccos': set(data['sacco'] for data in MATATU_DATA.values()),
        'active_matatus': sum(1 for data in MATATU_DATA.values() if data['status'] == 'Active')
    }
    return render(request, 'tracker/home.html', context)

def matatu_list(request):
    matatus = list(MATATU_DATA.values())
    return render(request, 'tracker/matatu_list.html', {'matatus': matatus})

def matatu_detail(request, matatu_id):
    matatu = get_object_or_404(MATATU_DATA, id=matatu_id)
    return render(request, 'tracker/matatu_detail.html', {'matatu': matatu})

def book_matatu(request, matatu_id):
    global booking_counter
    matatu = get_object_or_404(MATATU_DATA, id=matatu_id)
    
    if request.method == 'POST':
        # Get booking details from the form
        passenger_name = request.POST.get('passenger_name', '')
        seats = int(request.POST.get('seats', 1))
        pickup_point = request.POST.get('pickup_point', '')
        
        # Create booking
        booking = {
            'id': booking_counter,
            'matatu': matatu,
            'passenger_name': passenger_name,
            'seats': seats,
            'pickup_point': pickup_point,
            'total_fare': seats * int(matatu['fare'].split()[1]),  # Extract number from "KES 100"
            'status': 'Confirmed'
        }
        BOOKINGS.append(booking)
        booking_counter += 1
        
        # Show success message
        context = {
            'matatu': matatu,
            'booking': booking,
            'message': 'Booking confirmed successfully!'
        }
        return render(request, 'tracker/booking_confirmation.html', context)
    
    # GET request - show booking form
    return render(request, 'tracker/booking_form.html', {'matatu': matatu})

def my_bookings(request):
    return render(request, 'tracker/my_bookings.html', {'bookings': BOOKINGS})
