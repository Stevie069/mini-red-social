from flask import Flask, request, render_template_string, url_for

app = Flask(__name__)
posts = []

MAIN_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mini Red Social</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <div class="container">
        <h1>Página Principal - Posts</h1>
        <div class="posts-list">
            {% if posts %}
                {% for post in posts %}
                    <div class="post-item">
                        {{ post }}
                    </div>
                {% endfor %}
            {% else %}
                <p style="text-align: center; color: #666; font-style: italic;">¡Sé el primero en publicar algo chévere!</p>
            {% endif %}
        </div>
        <a href="/post" class="link-btn">Publicar nuevo post</a>
    </div>
</body>
</html>
'''

POST_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Publicar Post</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <div class="container">
        <h1>¡Publica un post chévere!</h1>
        <div class="form-container">
            <form method="POST">
                <textarea name="texto" rows="4" placeholder="Escribe tu texto aquí... ¿Qué tal un meme o un chiste? 😎" required></textarea><br>
                <input type="submit" value="Publicar">
            </form>
            <a href="/" class="link-btn">Volver a principal</a>
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(MAIN_TEMPLATE, posts=posts)

@app.route('/post', methods=['GET', 'POST'])
def post():
    if request.method == 'POST':
        texto = request.form['texto']
        if texto.strip():
            posts.append(texto)
        return render_template_string(MAIN_TEMPLATE, posts=posts)
    return render_template_string(POST_TEMPLATE)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
