from django.contrib import admin

from .models import PetQR


@admin.register(PetQR)
class PetQRAdmin(admin.ModelAdmin):
    list_display = ('id', 'pet_id', 'pet_name', 'owner_id', 'qr_token', 'lost', 'created_at')
    search_fields = ('pet_name', 'qr_token', 'breed')
    list_filter = ('lost', 'created_at')

git checkout shawaiz
     git add services/qr_identification/qr_codes/admin.py
    git commit -m "Improve QR admin filters"
git push origin shawaiz
    
   