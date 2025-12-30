from django.contrib import admin
from .models import AccountCreation

# Register your models here.


@admin.register(AccountCreation)
class AccountCreationAdmin(admin.ModelAdmin):
    list_display = ('firstname', 'lastname', 'email', 'account_type', 'balance')
    search_fields = ('firstname', 'lastname', 'email')
    list_filter = ('account_type',)
    list_editable = ('balance',)  # <--- ADMIN CAN EDIT BALANCE DIRECTLY

