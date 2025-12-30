import uuid
from django.db import models
from django.core.validators import EmailValidator, MinLengthValidator
from django.core.exceptions import ValidationError

# Create your models here.

class AccountCreation(models.Model):
    user_id = models.UUIDField(
        default = uuid.uuid4,
        editable = False,
        unique = True
    )
    firstname = models.CharField('First name', max_length=255)
    lastname = models.CharField('Last name', max_length=255)
    account_type = models.CharField(choices=[('savings', 'Savings account'), ('current account', 'Current account'), ('business account', 'Business account')])
    deposit = models.CharField('Amount depositing', max_length=20)
    balance = models.CharField('Account balance', default=00, max_length=20)

    date_of_birth = models.DateField('Date 0f Birth')
    marital_status = models.CharField('Marital status', max_length=255, choices=[('single', 'Single'), ('married', 'Married'), ('divorce', 'Divorce')])
    address = models.CharField("Address", max_length=255)
    occupation = models.CharField("Your occupation", max_length=255)
    country = models.CharField("Your country")
    email = models.CharField('Your email', max_length=30, validators=[EmailValidator()])
    phone = models.CharField('Phone number', validators=[MinLengthValidator(10)])
    next_of_kin = models.CharField("Next of kin", max_length=255)
    relationship = models.CharField("Relationship to next of kin", max_length=255)
    id_means = models.CharField("Means of identification", max_length=255)
    id_image = models.ImageField('Upload ID', upload_to='uploads/')
    
    def clean(self):
        super().clean()
        if self.phone and not self.phone.isdigit():
            raise ValidatorError({"phone" : "Phone number must contain digits"})
            
    def __str__(self):
        return f"{self.firstname} {self.lastname} {self.email}"
        
        
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['email', 'phone'],
                name='unique_userinfo_contact'
                )
            ]    
    


   


























   