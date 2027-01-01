from django.shortcuts import render

def home(request):
    featured_products =[
        {
            'brand': 'Chanel',
            'name': 'Classic Double Flap Medium Caviar',
            'price': '₹4,85,000',
            'condition': 'Excellent',
            'image': 'https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=core&w=600&q=80',
        },
        {
            'brand': 'Louis Vuitton',
            'name': 'Neverfull MM Monogram Canvas',
            'price': '₹1,45,000',
            'condition': 'Very Good',
            'image': 'https://images.unsplash.com/photo-1591561954557-26941169b49e?auto=format&fit=core&w=600&q=80',
        },
        {
            'brand': 'Gussi',
            'name': 'GG Marmont Matelasse Shoulder Bag',
            'price': '₹1,28,000',
            'condition': 'Pristine',
            'image': 'https://images.unsplash.com/photo-1566150905458-1bf1fc113f0d?auto=format&fit=core&w=600&q=80',
        },
    ]
    return render(request, 'core/home.html',{'featured_products': featured_products})

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')

def how_consignment_works(request):
    return render(request, 'core/how_consignment_works.html')

def customer_support(request):
    return render(request, 'core/customer_support.html')