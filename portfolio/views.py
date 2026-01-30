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
    html = f"""
            <nav>
                <a href="/">Accueil</a> |
                <a href="projets/liste/">Mes projets</a> |
                <a href="competence/">Mes compétences </a> |
                <a href="contact/">Contact</a> |
            </nav>
            <section>
                <h1>A propos de moi </h1>
                <p>
                    Lorem ipsum dolor sit, amet consectetur adipisicing elit. Officia ipsam voluptate quasi ab nobis d
                    oloribus vitae, eligendi enim facere porro sint 
                    blanditiis dolor dignissimos nam ducimus perferendis? Enim, ipsum rerum!
                </p>
            </section>
        """

    return HttpResponse(html)


def projet_list(request):

    # recuperer les projets
    projet_html = ''

    for id, pr in PROJETS.items():
        projet_html = f"""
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
            <a href='/'><--- Retour à l'accueil</a>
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


def projet_detail(request, projet_id):

    projet = PROJETS.get(projet_id)

    if projet:
        html = f"""
                <a href='/'><--- Retour à l'accueil</a>
                <h1> Projet #{projet_id} </h1>
                <h2> {projet['nom']} </h2>
                <hr>
                <p> {projet['description']} </p>
                """
    else:
        html = f"""
                
                <p> Article  {projet_id} non trouvé !  </p>
                <a href='/'><--- Retour à l'accueil</a>
                """
    return HttpResponse(html)


def competence(request):

    html = f"""
    <a href='/'><--- Retour à l'accueil</a>
        <h1> Mes competences </h1>
        <hr>
        <ul>
            <li> Python </li>
            <li> Django </li>
            <li> Git </li>
        </ul>
"""
    return HttpResponse(html)


def contact(request):
    
    html =f"""
        <a href='/'><--- Retour à l'accueil</a>
            <form  method="get">
                <input type="email" name="email" placeholder="votre adresse email"> <br>
                <textarea name="message" placeholder="le message"></textarea> <br>
              
                <button type="submit">Envoyer</button>
            </form>
        """  
    email = request.GET.get('email', '')

    if request.method == "GET" and 'email' in request.GET:
        print("dans la soumission get ........... ")
        
        message = request.GET.get('message', '')
        print("Dans la get request avec email ")
        html =f"""
            <h1> Message </h1>
            <p>Email : {email}</p>
            <p>Message : {message}</p>
        """
    
    return HttpResponse(html)