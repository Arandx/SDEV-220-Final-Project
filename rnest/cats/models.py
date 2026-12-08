from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Cat(models.Model):

    PERSONALITY_CHOICES = [
        ('friendly', 'Friendly'),
        ('shy', 'Shy / Reserved'),
        ('playful', 'Playful / Active'),
        ('independent', 'Independent'),
        ('affectionate', 'Affectionate / Calm'),
    ]

    STATUS_CHOICES = [
        ('medical_care', 'Under Medical Care'),
        ('available', 'Available for Foster/Adoption'),
        ('fostered', 'In foster home'),
        ('adopted', 'Adopted'),
    ]

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    breed = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='cats/', blank=True, null=True)
    personality_type = models.CharField(max_length=20, choices=PERSONALITY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')

    def __str__(self):
        return self.name

class Diet(models.Model):
    cat = models.OneToOneField(Cat, on_delete=models.CASCADE, related_name='diet')
    food_type = models.CharField(max_length=150, help_text="e.g., Hypoallergenic dry kibble, Wet food, etc.")
    frequency = models.CharField(max_length=100, help_text="e.g., Twice a day, Once a day, etc.")
    food_restrictions = models.TextField(blank=True, help_text="Allergies or restricted foods")

    def __str__(self):
        return f"Diet for {self.cat.name}"

class Medication(models.Model):
    cat = models.ForeignKey(Cat, on_delete=models.CASCADE, related_name='medications')
    med_name = models.CharField(max_length=150, help_text="Medication name")
    dose = models.CharField(max_length=100, help_text="e.g, 5 mg or 1 tablet")
    frequency = models.CharField(max_length=100, help_text="e.g., Every 8 hours, Once a day, etc.")
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.med_name} ({self.cat.name})"

class MedicalHistory(models.Model):
    PROCEDURE_CHOICES = [
        ('vaccine', 'Vaccine'),
        ('surgery', 'Surgery / Spay-Neuter'),
        ('checkup', 'General Checkup'),
        ('treatment', 'Treatment / Other'),
    ]

    cat = models.ForeignKey(Cat, on_delete=models.CASCADE, related_name='medical_history')
    date = models.DateField()
    medical_procedure = models.CharField(max_length=100, choices=PROCEDURE_CHOICES)
    notes = models.TextField()

    class Meta:
        ordering = ['-date']  # Orders by date descending

    def __str__(self):
        return f"{self.cat.name} - {self.get_medical_procedure_display()} on {self.date}"