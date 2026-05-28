from .models import Place
from django.views.generic import CreateView, ListView, DeleteView, DetailView, UpdateView
from .forms import PlaceForm, RegisterFrom

class PlaceListView():
    model = Place
    template_name = 'places/place_list.html'
    paginate_by = 6

    def get_queryset(self):
        return Place.objects.all()

class PlaceDeteilView(DetailView):
    model = Place
    template_name = 'places/place_list.html'

    def get_queryset(self):
        return Place.objects.all()

class PlaceCreateView(CreateView):
    model = Place
    form_class = PlaceForm
    template_name = 'places/place_form.html'

class PlaceUpdateView(UpdateView):
    model = Place
    form_class = PlaceForm
    template_name = 'places/place_form.html'
    # place = self.get_object()

class PlaceDeteilView(DetailView):
    model = Place
    template_name = 'places/place_delete.html'

class RegisterView(CreateView):
    from_class = RegisterFrom
    template_name = 'registration/register.html'

    def from_valid(self):
        response = super().form_valid(from)
        login(self.request, self.object)
        return  response