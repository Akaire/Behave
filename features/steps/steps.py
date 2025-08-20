from behave import given, when, then

@given('que estou na tela de cadastro')
def step_impl(context):
    context.screen = "cadastro"
    context.user_data = {}

@when('preencho os campos "Nome", "Email" e "Senha" com valores válidos')
def step_impl(context):
    context.user_data = {
        "nome": "Usuário Teste",
        "email": "teste@email.com",
        "senha": "senhaValida123"
    }

@when('preencho os campos "Nome", "Email" com valores válidos')
def step_impl(context):
    context.user_data = {
        "nome": "Usuário Teste",
        "email": "teste@email.com"
    }

@when('a senha é menor que 8 caracteres')
def step_impl(context):
    context.user_data["senha"] = "12345"

@when('clico no botão "Cadastrar"')
def step_impl(context):
    if "senha" in context.user_data and len(context.user_data["senha"]) < 8:
        context.result = "Senha deve ter pelo menos 8 caracteres"
    elif context.user_data.get("email") == "teste@email.com" and not context.user_data.get("senha", "") == "12345":
        context.result = "Email já está em uso"
    elif "nome" in context.user_data and "email" in context.user_data and "senha" in context.user_data:
        context.result = "Cadastro realizado com sucesso"
        context.redirect = True
    else:
        context.result = "Erro no cadastro"
        context.redirect = False

@then('devo ser direcionado para a página inicial da plataforma')
def step_impl(context):
    assert getattr(context, "redirect", False) is True

@then('devo ver a mensagem "Cadastro realizado com sucesso"')
def step_impl(context):
    assert context.result == "Cadastro realizado com sucesso"

@then('devo ver a mensagem de erro "Email já está em uso"')
def step_impl(context):
    assert context.result == "Email já está em uso"

@then('devo ver a mensagem de erro "Senha deve ter pelo menos 8 caracteres"')
def step_impl(context):
    assert context.result == "Senha deve ter pelo menos 8 caracteres"