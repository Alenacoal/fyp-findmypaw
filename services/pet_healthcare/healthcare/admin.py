from django.contrib import admin

from .models import PetMedicalProfile, VaccinationRecord


@admin.register(PetMedicalProfile)
class PetMedicalProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'pet_id', 'owner_id', 'updated_at')
    search_fields = ('pet_id', 'owner_id')


@admin.register(VaccinationRecord)
class VaccinationRecordAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'pet_id',
        'vaccine_name',
        'date_administered',
        'next_due_date',
    )
    search_fields = ('vaccine_name', 'veterinarian')
    list_filter = ('date_administered', 'next_due_date')

git checkout shawaiz
    git add services/pet_healthcare/healthcare/admin.py
git commit -m "Improve healthcare admin management"
git push origin shawaiz