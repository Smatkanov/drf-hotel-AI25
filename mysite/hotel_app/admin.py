from django.contrib import admin
from .models import (UserProfile,Country,City,Hotel,Service,ImageHotel,
                     ImageRoom,Room,Review,BookingHotel)

admin.site.register(UserProfile)
admin.site.register(Country)
admin.site.register(City)
admin.site.register(Hotel)
admin.site.register(Service)
admin.site.register(ImageHotel)
admin.site.register(ImageRoom)
admin.site.register(Room)
admin.site.register(Review)
admin.site.register(BookingHotel)


