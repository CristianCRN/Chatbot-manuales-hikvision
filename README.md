# Chatbot RAG — Manuales Técnicos Hikvision

Asistente técnico inteligente para consultar manuales de equipos de seguridad Hikvision usando RAG (Retrieval-Augmented Generation). Responde preguntas en español sobre configuración, instalación y solución de problemas, citando el manual y la página exacta de donde proviene la información.

- Proyecto no oficial. Sin afiliación con Hikvision. Desarrollado con fines educativos y de productividad personal.

---

##  ¿Qué problema resuelve?

En instalaciones de sistemas de seguridad es común necesitar información técnica específica de forma inmediata — cómo resetear una contraseña, configurar detección de movimiento, o agregar dispositivos a una plataforma. Buscar esa información en PDFs de cientos de páginas consume tiempo valioso en campo.

Este chatbot permite hacer preguntas en lenguaje natural y obtener respuestas precisas con la fuente exacta en segundos.

---

##  Ejemplos de uso

```
Pregunta: ¿Cómo reseteo la contraseña del grabador?
Respuesta: Para restablecer la contraseña del grabador, exporta el código QR 
y envíalo al correo electrónico mostrado. Recibirás el código de verificación 
en 5 minutos. Ingresa el código, la nueva contraseña y confirma la contraseña.
Fuente: Manual NVR (página 48)
```

---

##  Arquitectura del sistema

```
PDFs de manuales
      ↓
PyPDFLoader — extrae texto por página
      ↓
RecursiveCharacterTextSplitter — divide en chunks de 500 caracteres
      ↓
OpenAIEmbeddings — convierte cada chunk en vector numérico
      ↓
ChromaDB — almacena y busca vectores por similitud semántica
      ↓
FastAPI — expone el chatbot como API REST
      ↓
Respuesta en español con fuente citada
```

---

## Decisiones técnicas

**¿Por qué RAG y no fine-tuning?**
RAG permite agregar o actualizar manuales sin reentrenar ningún modelo. Es más económico, más rápido de implementar y más transparente — siempre puedes ver de dónde vino la respuesta.

**¿Por qué chunk_size=500 con overlap=50?**
Los manuales técnicos tienen instrucciones concentradas en párrafos cortos. Chunks de 500 caracteres capturan una idea completa sin mezclar contextos distintos. El overlap de 50 caracteres evita perder información que quede en el límite entre dos chunks.

**¿Por qué temperature=0?**
Para un asistente técnico se prioriza precisión y consistencia sobre creatividad. Temperature=0 hace que el modelo sea lo más determinístico posible — la misma pregunta siempre produce la misma respuesta.

**¿Por qué el prompt en inglés?**
GPT-3.5-turbo procesa instrucciones de comportamiento con mayor precisión en inglés (idioma dominante en su entrenamiento), mientras que la respuesta al usuario se genera en español. Esto resuelve el conflicto de tener contexto en inglés y preguntas en español.

**¿Por qué refactorizar en chatbot_core.py?**
Principio DRY (Don't Repeat Yourself) — la lógica del RAG es idéntica en el chatbot de terminal y en la API. Centralizarla en un módulo evita duplicación y permite cambiar el modelo, el prompt o los parámetros en un solo lugar.

---

##  Estructura del proyecto

```
chatbot-manuales-hikvision/
│
├── manuales/                  ← PDFs de manuales (no incluidos en el repo)
├── data/
│   └── vectorstore/           ← base de datos ChromaDB (generada localmente)
│
├── chatbot_core.py            ← lógica RAG centralizada
├── 01_indexar_manuales.py     ← indexa PDFs en ChromaDB
├── 02_chatbot.py              ← interfaz de chat en terminal
├── 03_api.py                  ← API REST con FastAPI
│
├── .env                       
├── .gitignore
├── requirements.txt
└── README.md
```

---

##  Instalación y uso

```bash
# 1. Clonar el repositorio
git clone https://github.com/CristianCRN/chatbot-manuales-hikvision.git
cd chatbot-manuales-hikvision

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
.\venv\Scripts\Activate.ps1        # Windows
source venv/bin/activate           # Linux/Mac

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Configurar API key
# Crear archivo .env con:
# OPENAI_API_KEY=tu_api_key_aqui

# 6. Agregar manuales PDF a la carpeta manuales/

# 7. Indexar los manuales (solo la primera vez o al agregar nuevos)
python 01_indexar_manuales.py

# 8a. Usar el chatbot en terminal
python 02_chatbot.py

# 8b. O levantar la API
python 03_api.py
# Documentación interactiva en: http://localhost:8000/docs
```

---

##  Stack tecnológico

| Herramienta | Uso |
|-------------|-----|
| Python 3.12 | Lenguaje principal |
| LangChain | Orquestación del pipeline RAG |
| ChromaDB | Base de datos vectorial |
| OpenAI API | Embeddings y generación de respuestas |
| FastAPI | API REST |
| Uvicorn | Servidor ASGI |
| PyPDF | Extracción de texto de PDFs |

---

##  Endpoints de la API

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Estado de la API |
| POST | `/consultar` | Enviar pregunta y recibir respuesta con fuentes |

**Ejemplo de request:**
```json
{
  "pregunta": "¿Cómo configuro la detección de movimiento?"
}
```

**Ejemplo de response:**
```json
{
  "respuesta": "Para configurar la detección de movimiento...",
  "fuentes": ["manuales/camara_domo.pdf (página 23)"]
}
```

---

##  Mejoras futuras

- Autenticación en la API para uso en producción
- Interfaz web con Streamlit
- Soporte para consultas en inglés
- Integración con más marcas de equipos de seguridad

---

##  Autor

**Cristian David López González**
Ingeniero Electrónico | Especialista en IA
[LinkedIn](https://www.linkedin.com/in/cristianlopez-7181a6239) · [GitHub](https://github.com/CristianCRN)
