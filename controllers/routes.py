from flask import render_template, request, redirect, url_for, redirect, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

def init_app(app):
    @app.before_request
    def check_auth():
        rotasPermitidas = ['home', 'login', 'cadastro', 'static']
        if request.endpoint in rotasPermitidas:
            return
        if 'usuario_id' not in session:
            return redirect(url_for('login'))





@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']
        senha_com_hash = generate_password_hash(senha, method='scrypt')
        novo_usuario = Usuario(nome=nome,email=email, senha=senha_com_hash)
        db.session.add(novo_usuario)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
        if request.method == 'POST':
            email = request.form['email']
            senha = request.form['senha']
            usuario = Usuario.query.filter_by(email=email).first()
            if usuario:
                if check_password_hash(usuario.senha, senha):
                    session['usuario_id'] = usuario.id
                    session['usuario_email'] = usuario.email
                    msgLogin = "Você foi autenticado com sucesso! Bem-vindo!"
                    flash(msgLogin, 'success')
                    return redirect(url_for('home'))
                else:
                    flash(
                        'Falha no login. Verifique os dados e tente novamente!', 'danger')
                    return redirect(url_for('login'))
            else:
                flash('O usuário informado não existe!', 'danger')
                return redirect(url_for('login'))
        return render_template('login.html')

@app.route('/logout', methods=['GET', 'POST'])
def logout():
        session.clear()
        return redirect(url_for('home'))
    
@app.route('/feed', methods=['GET', 'POST'])
def feed():
        imagens=Imagem.query.all()
        FILE_TYPES = set(['png', 'jpg', 'jpeg', 'gif', 'webp', 'svg'])
        def arquivos_permitidos(filename):
            return '.' in filename and filename.rsplit('.', 1)[1].lower() in FILE_TYPES 
        if request.method == 'POST':
            file = request.files['file']
            if not arquivos_permitidos(file.filename):
                flash("Arquivo não permitido! Envie somente arquivos de imagem.", 'danger')
                return redirect(request.url)
            filename = str(uuid.uuid4())
            imagem=Imagem(filename)
            db.session.add(imagem)
            db.session.commit()
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))  
            flash("Imagem recebida com sucesso!", 'success')
            return redirect(url_for('feed'))      
        return render_template('feed.html',imagens=imagens)
    
@app.route('/chat')
def chat():
        return render_template('chat.html', nickname=session.get('usuario_email'))