# app.py
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os
from datetime import datetime
import requests
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Cambiar en producción

# Configuración de la base de datos
DATABASE = 'coffee_learning.db'

def init_db():
    """Inicializar la base de datos"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Tabla de usuarios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            telefono TEXT,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabla de contenido educativo
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS content (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            media_url TEXT,
            media_type TEXT,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insertar contenido de ejemplo
    cursor.execute('''
        INSERT OR IGNORE INTO content (title, description, media_url, media_type, category)
        VALUES 
        ('Cultivo de Café Arábica', 'El café arábica es la variedad más cultivada y apreciada mundialmente. Requiere altitudes entre 600-2000 metros, temperaturas de 15-24°C y suelos bien drenados con pH entre 6.0-6.5. Su cultivo demanda cuidados específicos en sombra y manejo integrado de plagas.', 'https://images.unsplash.com/photo-1447933601403-0c6688de566e?w=500', 'image', 'cultivo'),
        ('Procesamiento Húmedo', 'El procesamiento húmedo o lavado es un método que resalta los sabores limpios y brillantes del café. Incluye despulpado, fermentación controlada de 12-36 horas, lavado exhaustivo y secado uniforme hasta 10-12% de humedad.', 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=500', 'image', 'procesamiento'),
        ('Comercialización Directa', 'La comercialización directa permite a los productores obtener mejores precios eliminando intermediarios. Requiere certificaciones de calidad, desarrollo de marca, canales de venta online y relaciones directas con tostadores y consumidores finales.', 'https://images.unsplash.com/photo-1442512595331-e89e73853f31?w=500', 'image', 'comercializacion')
    ''')
    
    conn.commit()
    conn.close()

# Funciones auxiliares
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def login_required(f):
    """Decorador para rutas que requieren autenticación"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

# Rutas principales
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/contenido')
def contenido():
    conn = get_db_connection()
    content_items = conn.execute('SELECT * FROM content ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('contenido.html', content_items=content_items)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['nombre']
            flash('Bienvenido!', 'success')
            return redirect(url_for('perfil'))
        else:
            flash('Email o contraseña incorrectos', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        password = request.form['password']
        
        conn = get_db_connection()
        
        # Verificar si el email ya existe
        existing_user = conn.execute('SELECT id FROM users WHERE email = ?', (email,)).fetchone()
        if existing_user:
            flash('El email ya está registrado', 'error')
            conn.close()
            return render_template('register.html')
        
        # Crear nuevo usuario
        password_hash = generate_password_hash(password)
        conn.execute(
            'INSERT INTO users (nombre, email, telefono, password_hash) VALUES (?, ?, ?, ?)',
            (nombre, email, telefono, password_hash)
        )
        conn.commit()
        conn.close()
        
        flash('Registro exitoso! Inicia sesión', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/perfil')
@login_required
def perfil():
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    conn.close()
    return render_template('perfil.html', user=user)

@app.route('/chat')
@login_required
def chat():
    return render_template('chat.html')

@app.route('/api/chat', methods=['POST'])
@login_required
def api_chat():
    """API endpoint para el chat con IA"""
    data = request.get_json()
    user_message = data.get('message', '')
    
    # Aquí integrarías con OpenAI API y tu base de datos vectorial
    # Por ahora, respuesta simulada
    bot_response = f"Gracias por tu pregunta sobre café: '{user_message}'. Como asistente especializado en cultivo, procesamiento y comercialización de café, puedo ayudarte con información detallada. ¿Te gustaría saber más sobre algún aspecto específico?"
    
    return jsonify({
        'response': bot_response,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada exitosamente', 'info')
    return redirect(url_for('home'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
