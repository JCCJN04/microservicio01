# Chat con DeepSeek - Microservicio Ollama

Este proyecto implementa un microservicio Flask que actúa como intermediario entre una interfaz web y Ollama, permitiendo chatear con el modelo DeepSeek.

## 🚀 Características

- **Interfaz web moderna**: Chat con diseño atractivo y responsive
- **Integración con Ollama**: Conexión directa con el modelo DeepSeek
- **API REST**: Endpoints para chat y verificación de modelos
- **CORS habilitado**: Permite peticiones desde cualquier origen
- **Manejo de errores**: Respuestas informativas en caso de problemas

## 📋 Prerrequisitos

1. **Python 3.7+** instalado en tu sistema
2. **Ollama** instalado y ejecutándose
3. **Modelo DeepSeek** descargado en Ollama

### Instalación de Ollama

1. Descarga Ollama desde [ollama.ai](https://ollama.ai)
2. Instala y ejecuta Ollama
3. Descarga el modelo DeepSeek:
   ```bash
   ollama pull deepseek
   ```

## 🛠️ Instalación

1. **Clona o descarga este proyecto**

2. **Instala las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verifica que Ollama esté ejecutándose**:
   ```bash
   ollama list
   ```

## 🚀 Uso

1. **Inicia el microservicio**:
   ```bash
   python app.py
   ```

2. **Abre tu navegador** y ve a:
   ```
   http://localhost:5000
   ```

3. **¡Comienza a chatear!** Escribe tu mensaje y presiona Enter o haz clic en "Enviar"

## 📡 Endpoints de la API

### POST `/api/chat`
Envía un mensaje al modelo DeepSeek.

**Request:**
```json
{
  "message": "Tu mensaje aquí"
}
```

**Response:**
```json
{
  "success": true,
  "response": "Respuesta del modelo DeepSeek",
  "model": "deepseek"
}
```

### GET `/api/respuesta`
Verifica que el servidor esté funcionando.

**Response:**
```json
{
  "mensaje": "Hola"
}
```

### GET `/api/models`
Obtiene la lista de modelos disponibles en Ollama.

## 🔧 Configuración

Puedes modificar la configuración en `app.py`:

```python
# URL base de Ollama (por defecto: localhost:11434)
OLLAMA_BASE_URL = "http://localhost:11434"

# Nombre del modelo a usar (por defecto: deepseek)
MODEL_NAME = "deepseek"
```

## 🐛 Solución de Problemas

### Error: "No se pudo conectar con Ollama"
- Verifica que Ollama esté ejecutándose
- Comprueba que el puerto 11434 esté disponible
- Ejecuta `ollama list` para verificar que el modelo esté instalado

### Error: "Modelo no encontrado"
- Descarga el modelo DeepSeek: `ollama pull deepseek`
- Verifica el nombre del modelo en la configuración

### Error: "Servidor no responde"
- Verifica que el microservicio esté ejecutándose en el puerto 5000
- Comprueba que no haya otro servicio usando el mismo puerto

## 📁 Estructura del Proyecto

```
microservicio01/
├── app.py              # Servidor Flask principal
├── requirements.txt    # Dependencias de Python
├── README.md          # Este archivo
└── templates/
    └── index.html     # Interfaz web del chat
```

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 🆘 Soporte

Si tienes problemas o preguntas:

1. Verifica que todos los prerrequisitos estén instalados
2. Revisa la sección de solución de problemas
3. Abre un issue en el repositorio

---

¡Disfruta chateando con DeepSeek! 🤖

