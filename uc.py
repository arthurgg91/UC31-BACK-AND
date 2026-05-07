from flask import Flask, render_template

app = Flask(__name__)

@app.route('/pizzaria/<sabor>')
def pizzaria(sabor):

    pizzas = {
        "calabresa": {
            "nome": "Pizza de Calabresa",
            "imagem": "https://www.sabornamesa.com.br/media/k2/items/cache/ada34cd2101afafaba465aad112ee3c1_XL.jpg"
        },

        "margherita": {
            "nome": "Pizza de ovo",
            "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQeLQMSZifQhf2WpC7p9G9HY3xpoPlz5E9VEQ&s"
        },

        "frango": {
            "nome": "Pizza de peixe",
            "imagem": ""
        }
    }

    if sabor in pizzas:
        return render_template(
            "index.html",
            nome=pizzas[sabor]["nome"],
            imagem=pizzas[sabor]["imagem"]
        )

    return "<h1>Sabor não disponível</h1>"


app.run(debug=True)