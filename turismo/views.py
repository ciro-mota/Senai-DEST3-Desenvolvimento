from django.shortcuts import render

def index(request):
    atracoes = [
        {
            'nome': 'Pelourinho',
            'descricao': 'Centro Histórico de Salvador, Patrimônio Mundial da UNESCO. Ruas de paralelepípedos, casarões coloniais coloridos e igrejas barrocas do século XVII.',
        },
        {
            'nome': 'Elevador Lacerda',
            'descricao': 'Símbolo de Salvador, conecta a Cidade Alta à Cidade Baixa com uma vista deslumbrante da Baía de Todos os Santos desde 1873.',
        },
        {
            'nome': 'Farol da Barra',
            'descricao': 'O farol mais antigo das Américas, erguido em 1698. O pôr do sol visto daqui é um dos mais famosos do Brasil.',
        },
        {
            'nome': 'Mercado Modelo',
            'descricao': 'O maior mercado de artesanato da Bahia, com mais de 250 lojas oferecendo rendas, cerâmicas, instrumentos e temperos típicos.',
        },
        {
            'nome': 'Praia do Porto da Barra',
            'descricao': 'Considerada uma das melhores praias urbanas do Brasil, com águas calmas e transparentes dentro da baía.',
        },
        {
            'nome': 'MAM - Museu de Arte Moderna',
            'descricao': 'Localizado na antiga estação de trem, o MAM exibe arte contemporânea brasileira e internacional, além de oferecer uma vista panorâmica da baía de todos os santos.',
        },
    ]
    return render(request, 'turismo/index.html', {'atracoes': atracoes})

def sobre(request):
    return render(request, 'turismo/sobre.html')

def contato(request):
    return render(request, 'turismo/contato.html')