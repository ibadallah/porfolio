from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

PROJETS = {

    1: {
        'nom': 'projet 1',
        'description': 'orem ipsum dolor sit, amet consectetur adipisicing elit. Error molestias pariatur rem nemo dolor el v'
    },
    2: {
        'nom': 'projet 2',
        'description': 'orem ipsum dolor sit, amet consectetur adipisicing elit. Error molestias pariatur rem nemo dolor el v'
    },
    3: {
        'nom': 'projet 3',
        'description': 'orem ipsum dolor sit, amet consectetur adipisicing elit. Error molestias pariatur rem nemo dolor el v'
    },
    4: {
        'nom': 'projet 4',
        'description': 'orem ipsum dolor sit, amet consectetur adipisicing elit. Error molestias pariatur rem nemo dolor el v'
    }
}

def home(request):

    return HttpResponse("<h1>Page d'acceuil </h1>")


def projet_list(request):

    # recuperer les projets
    projet_html = ''

    for id, pr in PROJETS.items():
        projet_html += f"""
                    <tr>
                        <td style='padding:2px'>{id}</td>
                        <td style='padding:2px'>{pr['nom']} </td>
                        <td style='padding:2px'>{pr['description']}
                        </td>
                        <td style='padding:2px'>
                            <a href="">voir</a>
                        </td>
                    </tr>
        """

    html = f"""
            <h1>Mes projets </h1>

            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Nom</th>
                        <th>Description</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                
                    {projet_html}
                </tbody>
            </table>
        """
    return HttpResponse(html)
