# 🤖 Alura Agente - Asistente IA de Recursos Humanos

## 📝 Descripción del Proyecto
Este proyecto es un agente conversacional basado en Inteligencia Artificial, diseñado para leer, comprender y responder preguntas sobre el Manual Interno de Recursos Humanos de la empresa consultora "ContaGlobal". El agente permite a los empleados resolver dudas sobre políticas, beneficios y seguridad en lenguaje natural de manera instantánea. Fue desarrollado como parte del desafío **"Alura Agente"**.

## 🏗️ Arquitectura y Tecnologías
El proyecto implementa la arquitectura **RAG (Retrieval-Augmented Generation)** utilizando las siguientes herramientas:
* **Python:** Lenguaje principal.
* **LangChain:** Framework para orquestar la carga de documentos (PyPDFDirectoryLoader), la fragmentación de texto y la cadena de Q&A (RetrievalQA).
* **Cohere:** Utilizado para la generación de Embeddings (`embed-multilingual-v3.0`) y como el Large Language Model (LLM) principal (`command-r`) para sintetizar respuestas.
* **FAISS:** Base de datos vectorial local para almacenar y recuperar información semántica velozmente.

## 💬 Ejemplos de Preguntas y Respuestas

**Usuario:** *¿Cuántos días de teletrabajo tengo a la semana?*
**Agente:** Según el manual, ContaGlobal opera bajo un modelo híbrido, por lo que tienes derecho a 2 días de teletrabajo a la semana.

**Usuario:** *¿Cómo puedo reportar un fraude contable interno?*
**Agente:** Contamos con un canal de denuncias anónimas llamado "LineaEticaContaGlobal" que está disponible 24/7 para reportar cualquier comportamiento sospechoso o contrario al código de ética.

## ⚙️ Instrucciones de Instalación y Ejecución Local

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/alura-agente-hr.git](https://github.com/tu-usuario/alura-agente-hr.git)
   cd alura-agente-hr