from django.shortcuts import render


def index(request):
    data = {
        'surname': 'Филиппи',
        'name': 'Данила',
        'patronymic': 'Андреевич',
        'group': '444',
    }
    return render(request, 'test_app/index.html', data)
