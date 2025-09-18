#### link do video -> https://youtu.be/MrswR-MtSlk
##


import sqlite3, time
from datetime import datetime
import re


def leiaInt(msg):
    ok = False
    valor = 0
    while True:
        opcao = str(input(msg))
        if opcao.isnumeric():
            valor = int(opcao)
            ok = True
        else:
            print()
            print('\033[0;31mERRO! Digite uma opção valida.\033[m')
            print()
            print(f"MENU:\n[1]Vagas\n[2]Parceiros\n[3]Sobre a IBM\n[4]FAQs\nDigite a opção escolhida: ")
            print()
        if ok:
            break
    return valor


def menu():
    x = print(
        f"MENU:\n[1]Vagas\n[2]Parceiros\n[3]Sobre a IBM\n[4]FAQs")
    return x


def separaLinha():
    x = print('_' * 220)
    return x


def vaga(x):
    if x == 1:
        print('  [1]Para procurar uma vaga\n  [2]Ver vagas disponiveis ')
        print()
        escolha = int(input('  Digite a opção escolhida: '))
        if escolha == 1:
            print()
            busca = input('  Digite sua Area de trabalho para verificar se existe alguma vaga disponivel:')
            if (busca in vagasDisponiveis):
                print(f"  Achamos uma vaga de {busca}")
                candidatar = input('  Deseja se candidatar a vaga?').upper()
                if candidatar == 'S':
                    print(
                        f'  É nessa parte que acontecerá a entrada de dados do currículo do usuário. Um molde de como será o preenchimento do currículo estará\ndisponível nessa aba a fim de instruir a correta digitação dos campos necessários para que possam ser enviados e concorridos no recrutamento de funcionários na empresa.')

            else:
                print("  Vaga não encontrada")
        if escolha == 2:
            for i in vagasDisponiveis:
                print('  ', i)



def parceiros(x):
    if x == 2:
        print(
            f'Parceiros\n\nNa página dos parceiros, o usuário fica à mercê de informações sobre as redes de conexões da IBM, a presença dela nos diversos países\ne o seu impacto nos diversos setores empresariais pelo mundo.')


def sobre(x):
    if x == 3:
        print(
            f'A história da IBM começou no século XIX com Herman Hollerit, quando o estatístico desenvolveu máquinas elétricas para a contagem de dados do censo de 1890 dos Estados Unidos. Em 1911, duas outras companhias, a International Time Recording Co., de registradores mecânicos de tempo, e a Computing Scale Co., de instrumentos de aferição de peso, se juntaram ao negócio, fundando a Computing Tabulating Recording Co. - CTR.\nEm 1924, sob o comando de Thomas J. Watson, a CTR recebeu o nome de International Business Machines. A partir de então, a companhia se tornou referência em soluções para a indústria e o comércio. Atualmente, a IBM desenvolve, fabrica e vende hardware e software, incluindo sistemas de inteligência artificial, deep learning e supercomputadores. Entre suas invenções estão o PC, os códigos de barras e o supercomputador Watson. Além disso, a companhia trabalha com infraestrutura de tecnologia da informação, serviços de armazenamento de dados, hospedagem de sites, consultorias de negócios e outros. Hoje, a missão da IBM é oferecer soluções rápidas e criativas para problemas de gerenciamento da informação.\nSeus valores são a dedicação ao sucesso dos clientes, a inovação para empresas e o mundo e a confiança/responsabilidade em todos os relacionamentos.A IBM chegou ao Brasil em 1917, ainda com o nome de CTR, para organizar e executar o censo brasileiro de 1920. O Brasil foi o primeiro país a receber as operações da companhia fora dos Estados Unidos.')



def faqs(x):
    if x == 4:
        print(
            '  PERGUNTAS FREQUENTES:\n  1.Como faço para saber se existe vagas disponiveis na minha aréa?\n  2.Onde fica a sede da IMB no brasil?\n  3.Quem fundou da ibm?\n')
        faqs_opcao = input('  Digite o numero da pergunta: ')
        while faqsEscolha == 'S':
            if faqs_opcao == 1:
                print(
                    '  1.Como faço para saber se existe vagas disponiveis na minha aréa?\n  Para saber se existe alguma vaga na sua aréa, basta seguir os seguintes passos\n  1.Volte para o menu\n  2.selecione a opção Vagas\n  3.Escolha a opção buscar vaga\n  4. Digite sua aréa\n  Pronto, azendo isso você irá visualizar se existe ou não uma vaga na sua aréa. ')
            if faqs_opcao == 2:
                print(
                    '  2.Onde fica a sede da IMB no brasil?\n  A sede da IBM no brasil fica localizada em Vila Mariana, São Paulo - SP')
            if faqs_opcao == 3:
                print(
                    '  3.Quem é o dono da ibm?\n  Charles Ranlett Flint foi o fundador da Computing-Tabulating-Recording Company, que mais tarde se tornou a IBM.')
            faqsEscolha = input('Deseja ver outra pergunta frequentes? [S] ou [N]')


def erroOpcao(x):
    if x > 4 and x < 1:
        print("\033[0;31mERRO! Digite uma opção valida.\033[m\n")


def erro(x):
    while x not in "SN":
        print()
        print('\033[0;31mERRO! Digite uma opção valida.\033[m\n')
        x = str(input('Por favor, Digite [S] para sim ou [N] para não para voltar ao menu: ')).strip().upper()[0]

def erro2(x):
    while x > 2:
        print()
        print('\033[0;31mERRO! Digite uma opção valida.\033[m\n')
        y = int(input('  [1]Cadastrar\n  [2]Entrar\n  digite sua escolha: '))
        return y



def verificarEmail(email):
    regex = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
    x = 1
    while x == 1:
        if (re.search(regex, email)):
            x += 1

        else:
            print()
            print("Email invalido!  forma correta: exemplo@exemplo.com ")
            e = str(input("Digite seu email: "))
            if (re.search(regex, e)):
                print('Email valido!')
                print()
                x += 1



continuar = "S"
cadastrado = {'login': 'adm@adm.com', 'senha': '1234', 'nome': 'Administrador'}
cadastrar = {}
vagasDisponiveis = ['tecnico de informatica', 'desenvolvedor', 'estagio ti']
nome = []
senha = []
cont3 = 'S'
cont2 = 'S'
cont = 'S'
fazerLogin = 'S'

# programa principal


while fazerLogin == 'S':
    print()
    print('  Bem-vindo ao Hire System')
    print()
    print('  [1]Cadastrar\n  [2]Entrar')
    print()
    tipoAcesso = int(input('  digite sua escolha: '))
    if tipoAcesso == 1:
        while cont == 'S':
            separaLinha()
            print(' ' * 10, "C A D A S T R O")
            time.sleep(1)
            n = str(input("  Digite seu nome: "))
            cadastrado['nome'] = n
            e = str(input("  Digite seu email: "))
            verificarEmail(e)
            cadastrado['login'] = e
            t = input("  Digite um senha: ")
            cadastrado['senha'] = t
            print(f"  Cadastrado com sucesso! seja bem vindo {cadastrado['nome']}!")
            separaLinha()
            cont = 'N'
            separaLinha()
    elif tipoAcesso == 2:
        while cont2 == 'S':
            separaLinha()
            print(' ' * 10, "L O G I N")
            time.sleep(1)
            print('  Para testar o modo adm digite o seguinte email: adm@adm.com  senha: 1234')
            print()
            login = input('  Digite seu email: ')
            verificarEmail(login)
            if login == cadastrado['login']:
                senh = input('  Digite sua senha: ')
                if senh == cadastrado['senha']:
                    separaLinha()
                    print('  Login efetuado com sucesso!')
                    cont2 = 'N'
                    separaLinha()
                else:
                    print('  SENHA ERRADA!')


            else:
                print('  EMAIL NÃO CADASTRADO!')

        if login == 'adm@adm.com':
            while cont3 == 'S':
                menuAdm = int(
                    input('  M E N U    A D M\n  [1]Cadastrar vagas\n  [2]Ver vagas\n\n  Digite sua escolha: '))
                print()
                if menuAdm == 1:
                    novaVaga = 'S'
                    while novaVaga == 'S':
                        print('  C A D A S T R A R    N O V A    V A G A')
                        nomeVaga = input('  Nome da area: ')
                        vagasDisponiveis.append(nomeVaga)
                        informacoes = input('Digite um breve texto para informar sobre a vaga: ')
                        print('  Vaga cadastrada com sucesso!')
                        separaLinha()
                        novaVaga = input('  deseja cadastrar mais uma vaga? [S]im ou [N]ão: ').upper()
                if menuAdm == 2:
                    for i in vagasDisponiveis:
                        print(i)

                cont3 = input('  Deseja voltar ao menu? [S] ou [N] ').upper()
                separaLinha()

        else:
            while continuar == "S":
                separaLinha()
                menu()
                separaLinha()
                opcao = leiaInt("  Digite o numero da opção você quer acessar: ")
                separaLinha()
                vaga(opcao)
                parceiros(opcao)
                sobre(opcao)
                if opcao == 4:
                    print(
                        '  PERGUNTAS FREQUENTES:\n  1.Como faço para saber se existe vagas disponiveis na minha aréa?\n  2.Onde fica a sede da IMB no brasil?\n  3.Quem fundou da ibm?\n')
                    faqsOpcao = int(input('  Digite o numero da pergunta: '))
                    if faqsOpcao == 1:
                        print('  1.Como faço para saber se existe vagas disponiveis na minha aréa?\n  Para saber se existe alguma vaga na sua aréa, basta seguir os seguintes passos\n  1.Volte para o menu\n  2.selecione a opção Vagas\n  3.Escolha a opção buscar vaga\n  4. Digite sua aréa\n  Pronto, azendo isso você irá visualizar se existe ou não uma vaga na sua aréa. ')
                    if faqsOpcao == 2:
                        print('  2.Onde fica a sede da IMB no brasil?\n  A sede da IBM no brasil fica localizada em Vila Mariana, São Paulo - SP')
                    if faqsOpcao == 3:
                        print('  3.Quem é o dono da ibm?\n  Charles Ranlett Flint foi o fundador da Computing-Tabulating-Recording Company, que mais tarde se tornou a IBM.')
                erroOpcao(opcao)
                separaLinha()
                continuar = str(input(f"  Deseja voltar ao menu? Digite [S] para sim ou [N] para não: ")).strip().upper()[0]
                erro(continuar)
    else:
        print("\033[0;31mERRO! Digite uma opção valida.\033[m\n")

    fazerLogin = input('  Deseja voltar a pagina inicial e fazer login? [S]im ou [N]ão ').upper()
    separaLinha()
