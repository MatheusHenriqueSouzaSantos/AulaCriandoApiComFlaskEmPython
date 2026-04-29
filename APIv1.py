from flask import Flask, jsonify,request

#criando a api
#para que serve? __name__
app= Flask(__name__)

#bd
usuarios={
    "1": {
        "nome" : "bob esponja",
        "email": "bobespnjacalcaquadrada@b.com",
        "senha": "1234"
    },
    "2": {
        "nome" : "patrick estrela",
        "email": "patrickestrela@p.com",
        "senha": "5678"
    },
    "3": {
        "nome" : "miranha",
        "email": "petherparker@m.com",
        "senha": "mudar123"
    }
}

#rota para pegar usuario por id

@app.route("/usuario/<id_usuario>", methods=["GET"])

def get_usuario(id_usuario):
    # buscando usuario na lista passado na rota
    usuario=usuarios.get(id_usuario)
    if usuario:
        return jsonify(usuario),200
    return jsonify({"erro": "usuario não encontrado"}),404

#rota pra cadastrar usuario

@app.route("/usuario",methods=["POST"])
def criar_usuario():
    #pegar os dados do body para essa variavel
    novo_usuario=request.json
    #criar o id do usuario(tamanho da lista mais um)
    id_usuario_novo=str(len(usuarios)+1)
    #incluindo usuario novo na lista com o seu id como chave
    usuarios[id_usuario_novo]=novo_usuario
    return jsonify("id_usuario:"+ id_usuario_novo),201

#rodando se for main o nome
if __name__=='__main__':
    app.run()