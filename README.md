# Projeto – Tecnologias Emergentes

## Nome da Aplicação

**TaskFlow – Gerenciador de Tarefas**

---

# Descrição do Projeto

O projeto **TaskFlow** consiste em uma aplicação web desenvolvida para auxiliar usuários no gerenciamento de tarefas do dia a dia. A aplicação permitirá cadastrar, visualizar, editar e excluir tarefas, utilizando o conceito de CRUD (Create, Read, Update e Delete).

Além disso, os dados cadastrados serão armazenados em um banco de dados, garantindo persistência das informações mesmo após o encerramento da aplicação.

O sistema será simples, intuitivo e voltado para organização pessoal e estudantil.

---

# Objetivo da Aplicação

O objetivo da aplicação é facilitar o controle e acompanhamento de tarefas pessoais ou profissionais, permitindo que o usuário organize suas atividades de maneira prática e eficiente.

A aplicação também tem como finalidade aplicar os conhecimentos adquiridos na disciplina de Tecnologias Emergentes, utilizando ferramentas modernas de desenvolvimento de software, integração com banco de dados e versionamento de código.

---

# Funcionalidades do Sistema

A aplicação contará com as seguintes funcionalidades:

* Cadastro de tarefas;
* Visualização da lista de tarefas;
* Edição de tarefas existentes;
* Exclusão de tarefas;
* Marcação de tarefas concluídas;
* Persistência de dados em banco de dados.

---

# Tecnologias Utilizadas

As seguintes tecnologias serão utilizadas no desenvolvimento do projeto:

## Front-end
* HTML5
* CSS3
* JavaScript

## Back-end
* Python
* Flask

## Banco de Dados
* SQLite (Utilizado para a persistência dos dados de forma local e segura)

## Controle de Versão
* Git
* GitHub (Código da aplicação totalmente hospedado em repositório público)

---

# Ambiente de Desenvolvimento Utilizado

Para a construção, codificação e validação da aplicação, foi configurado o seguinte ambiente de software:
* **Sistema Operacional:** Windows 11
* **Editor de Código (IDE):** Visual Studio Code (VS Code)
* **Gerenciador de Ambientes:** Python `venv` (Para o isolamento das dependências da aplicação)
* **Navegador Web para Testes:** Google Chrome / Microsoft Edge

---

# Requisitos de Sistema

Para conseguir executar e rodar esta aplicação localmente, a máquina de destino precisa atender aos seguintes requisitos mínimos:
* **Python:** Versão 3.10 ou superior instalada.
* **Gerenciador de Pacotes:** `pip` (geralmente integrado à instalação do Python).
* **Navegador Web:** Qualquer navegador moderno com suporte a HTML5, CSS3 e JavaScript.

---

# Instruções de Instalação e Execução

Siga o passo a passo abaixo no terminal para clonar o repositório do GitHub e rodar o projeto localmente:

1. **Clonar o repositório:**
   ```bash
   git clone [https://github.com/SimoneSoaress/taskflow.git](https://github.com/SimoneSoaress/taskflow.git)
   cd taskflow

Criar o ambiente virtual de isolamento: python -m venv venv

Ativar o ambiente virtual (Windows): .\venv\Scripts\activate

Instalar as dependências do projeto: pip install -r requirements.txt

Executar o servidor Flask: python app.py

Acessar a aplicação: Abra o navegador e acesse: http://127.0.0.1:5000/Testes 

Automatizados A aplicação conta com uma estrutura voltada para a execução de testes automatizados, que validam o comportamento das rotas do servidor e a integridade das operações do banco de dados (CRUD) de forma rápida.Para executar os testes do sistema, digite o seguinte comando no terminal:

Bashpython -m unittest discover -s tests

# ✨ Práticas de Código Limpo (Clean Code) Aplicadas
Práticas de Código Limpo são aplicadas visando a legibilidade e a manutenibilidade do software, o desenvolvimento do TaskFlow aplicou os seguintes conceitos de código limpo:

Nomes Significativos: Variáveis, rotas e funções possuem nomes claros e autoexplicativos em português (ex: cadastrar_tarefa(), excluir_tarefa()).

Responsabilidade Única: Cada função no back-end e cada script no front-end lida com apenas uma ação ou comportamento específico por vez.

Separação de Conceitos: Organização rigorosa de pastas, onde arquivos de estilo e scripts visuais ficam em static/ e as estruturas de página ficam em templates/.

Tratamento Elementar de Erros: Validações de campos para impedir o cadastro de tarefas em branco ou dados inconsistentes.

# 🧪 Testes Automatizados

A aplicação conta com uma estrutura voltada para a execução de testes automatizados, que validam o comportamento das rotas do servidor e a integridade das operações do banco de dados (CRUD) de forma rápida.

Para executar os testes do sistema, digite o seguinte comando no terminal:
'''bash
python -m unittest discover -s tests


# 🛠️ Padrão de Projeto Utilizado (Design Patterns)
Padrão Arquitetural MVC (Model-View-Controller) Adaptado: O projeto estrutura-se de forma alinhada ao ecossistema clássico do framework Flask, dividindo as responsabilidades do sistema em três pilares básicos:

Model (Modelo): Gerenciamento e persistência das tabelas e dados através do banco de dados SQLite.

View (Visão): A interface visual do usuário gerada pelas páginas HTML localizadas na pasta templates/.

Controller (Controlador): Concentrado no arquivo central app.py, responsável por escutar as requisições do usuário, processar a lógica no banco e devolver a resposta adequada para a tela.

# 🎯 Público-Alvo
O sistema será destinado a estudantes, profissionais e qualquer pessoa que deseje organizar tarefas e compromissos de forma simples e prática.


# 🤝 Como Contribuir para o Projeto
Se quiser sugerir melhorias ou corrigir bugs:

Faça um Fork deste repositório.

Crie uma nova branch com a sua modificação: git checkout -b minha-melhoria.

Salve suas alterações e faça um commit: git commit -m 'feat: Adiciona melhoria visual'.

Envie para o GitHub: git push origin minha-melhoria.

Abra um Pull Request para análise.

# ✅ Considerações Finais
Este projeto permitirá aplicar conceitos importantes relacionados ao desenvolvimento web, banco de dados, organização de projetos e boas práticas de programação.

Além disso, o desenvolvimento da aplicação contribuirá para o aprimoramento das habilidades práticas na área de tecnologia e desenvolvimento de software.

---

<div align="center">
  <table border="0">
    <tr>
      <td>
        <img src="https://raw.githubusercontent.com/SimoneSoaress/Estrutura_de_Dados/main/avatarAssinado.png" width="45" height="45" style="border-radius:50%">
      </td>
      <td>
        <font size="5">Desenvolvido por <b>Simone Mayara Soares</b></font>
      </td>
    </tr>
  </table>

  <p align="center">
    <a href="https://www.linkedin.com/in/mayaradsoaress/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
    &nbsp;
    <a href="https://github.com/SimoneSoaress" target="_blank"><img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
  </p>
</div>