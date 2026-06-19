import pytest

# 1. Listar produtos quando o banco está vazio
def test_listar_produtos_vazio(client):
    response = client.get("/produtos")
    assert response.status_code == 200
    assert response.json() == []

# 2. Criar produto e verificar persistência no banco
def test_criar_produto(client):
    payload = {"nome": "Teclado Mecânico", "preco": 250.0, "estoque": 10}
    response = client.post("/produtos", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Teclado Mecânico"
    assert "id" in data

# 3. Criar produto e verificar que aparece na listagem
def test_produto_na_listagem(client):
    client.post("/produtos", json={"nome": "Mouse", "preco": 50.0})
    response = client.get("/produtos")
    assert len(response.json()) == 1
    assert response.json()[0]["nome"] == "Mouse"

# 4. Buscar produto por id — caso de sucesso
def test_buscar_produto_por_id(client, produto_existente):
    id_produto = produto_existente["id"]
    response = client.get(f"/produtos/{id_produto}")
    assert response.status_code == 200
    assert response.json()["nome"] == produto_existente["nome"]

# 5. Buscar produto com id inexistente — deve retornar 404
def test_buscar_produto_inexistente(client):
    response = client.get("/produtos/9999")
    assert response.status_code == 404

# 6. Deletar produto — deve retornar 204
def test_deletar_produto(client, produto_existente):
    id_produto = produto_existente["id"]
    response = client.delete(f"/produtos/{id_produto}")
    assert response.status_code == 204

# 7. Deletar produto e confirmar remoção com GET subsequente
def test_confirmar_delecao(client, produto_existente):
    id_produto = produto_existente["id"]
    client.delete(f"/produtos/{id_produto}")
    response = client.get(f"/produtos/{id_produto}")
    assert response.status_code == 404

# 8. Deletar produto inexistente — deve retornar 404
def test_deletar_produto_inexistente(client):
    response = client.delete("/produtos/9999")
    assert response.status_code == 404

# 9. Teste parametrizado cobrindo payloads inválidos (status 422)
@pytest.mark.parametrize("payload", [
    {"nome": "", "preco": 10.0},          # Nome vazio
    {"nome": "Produto", "preco": -1.0},    # Preço negativo
    {"nome": "Produto", "preco": 0},       # Preço zero
    {"preco": 10.0},                       # Falta nome
])
def test_payloads_invalidos(client, payload):
    response = client.post("/produtos", json=payload)
    assert response.status_code == 422

# 10. Teste que valide que o banco está isolado entre execuções
def test_isolamento_banco_parte_1(client):
    client.post("/produtos", json={"nome": "Prod 1", "preco": 10.0})
    response = client.get("/produtos")
    assert len(response.json()) == 1

def test_isolamento_banco_parte_2(client):
    # Se o isolamento funcionar, a listagem deve estar vazia mesmo após o teste anterior
    response = client.get("/produtos")
    assert len(response.json()) == 0

# 11. Teste de valores padrão
def test_valores_padrao_produto(client):
    payload = {"nome": "Monitor", "preco": 800.0}
    response = client.post("/produtos", json=payload)
    data = response.json()
    assert data["estoque"] == 0
    assert data["ativo"] is True
