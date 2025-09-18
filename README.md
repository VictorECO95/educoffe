# CaféEduca - Sistema de Formación Cafetera

Sistema web integral para la formación en cultivo, procesamiento y comercialización del café.

## Características

- **Homepage**: Información del proyecto y características principales
- **Contenido Educativo**: Paneles interactivos con imágenes/videos y descripciones
- **Sistema de Usuarios**: Registro, login y perfiles personalizados
- **Chat con IA**: Asistente especializado en café con capacidades RAG
- **Diseño Responsivo**: Optimizado para dispositivos móviles y desktop

## Paleta de Colores

- **Verde Claro** (RGB 101, 153, 56): Color primario
- **Amarillo Dorado** (RGB 255, 204, 0): Color secundario  
- **Marrón Cálido** (RGB 101, 67, 33): Color de apoyo
- **Neutros**: Blanco y negro para contenido

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:
```bash
python app.py
```

3. Acceder en: http://localhost:5000

## Estructura del Proyecto

```
coffee_learning_app/
├── app.py                 # Aplicación principal Flask
├── coffee_learning.db     # Base de datos SQLite (se crea automáticamente)
├── templates/
│   ├── base.html         # Template base
│   ├── home.html         # Página de inicio
│   ├── contenido.html    # Sección de contenido educativo
│   ├── login.html        # Formulario de login
│   ├── register.html     # Formulario de registro
│   ├── perfil.html       # Perfil de usuario
│   └── chat.html         # Chat con IA
└── requirements.txt      # Dependencias

## Configuración del Chat IA

Para integrar con OpenAI GPT y base de datos vectorial, actualiza la función `api_chat()` en `app.py`:

1. Obtén tu API key de OpenAI
2. Configura tu base de datos vectorial (Pinecone, Weaviate, etc.)
3. Implementa la lógica RAG en la función

## Base de Datos

La aplicación usa SQLite con las siguientes tablas:

- **users**: Información de usuarios registrados
- **content**: Contenido educativo (título, descripción, media)

## Funcionalidades Implementadas

✅ Homepage con información del proyecto
✅ Sistema de registro y autenticación
✅ Sección de contenido con filtros
✅ Perfil de usuario con progreso
✅ Chat con IA (interfaz completa)
✅ Diseño responsivo con paleta de colores especificada
✅ Base de datos SQLite integrada

## Próximas Mejoras

- Integración completa con OpenAI API
- Sistema de base de datos vectorial para RAG
- Subida de archivos multimedia
- Sistema de progreso y certificaciones
- Panel de administración