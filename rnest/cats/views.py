from django.shortcuts import render, get_object_or_404, redirect
from .models import Cat

# Create your views here.
def cat_gallery(request):
    cats = Cat.objects.all()
    return render(request, 'cats/cat_gallery.html', {'cats': cats}) 

def cat_detail(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    diet = getattr(cat, 'diet', None)
    medications = cat.medications.filter(active=True)
    history = cat.medical_history.all()

    return render(request, 'cats/cat_detail.html', {
        'cat': cat,
        'diet': diet,
        'medications': medications,
        'history': history,
    })

def add_cat(request):
    if request.method == 'POST':
        cat_form = CatForm(request.POST, request.FILES)
        diet_form = DietForm(request.POST)

        if cat_form.is_valid() and diet_form.is_valid():
            cat = cat_form.save(commit=False)
            cat.save()

            diet = diet_form.save(commit=False)
            diet.cat = cat
            diet.save()
            return redirect('cat_detail', cat_id=cat.id)
        else:
            cat_form = CatForm() # Forms in forms.py
            diet_form = DietForm()

        return render(request, 'cats/cat_form.html', {
            'cat_form': cat_form,
            'diet_form': diet_form,
        })

def assign_medication(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    if request.method == 'POST':
        form = MedicationForm(request.POST)
        if form.is_valid():
            med = form.save(commit=False)
            med.cat = cat
            med.save()
            return redirect('cat_detail', cat_id=cat.id)
        else:
            form = MedicationForm()

        return render(request, 'cats/assign_med.html', {
            'form': form,
            'cat': cat,
        })

def add_medical_record(request, cat_id):
    cat = get_object_or_404(Cat, id=cat_id)
    if request.method == 'POST':
        form = MedicalHistoryForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.cat = cat
            record.save()
            return redirect('cat_detail', cat_id=cat.id)
    else:
        form = MedicalHistoryForm()

    return render(request, 'cats/add_medical_record.html', {
        'form': form,
        'cat': cat,
    })