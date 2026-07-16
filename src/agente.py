import os
import warnings
from dotenv import load_dotenv

# Esto apaga las advertencias amarillas/rojas en la terminal para que se vea limpio
warnings.filterwarnings("ignore")

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_cohere import CohereEmbeddings, ChatCohere
from langchain_community.vectorstores import FAISS

# Usamos el núcleo estable de LangChain (sin usar 'chains')
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def main():
    load_dotenv()
    
    if not os.getenv("COHERE_API_KEY"):
        print("Error: Por favor configura COHERE_API_KEY en tu archivo .env")
        return

    print("Iniciando el Agente de Recursos Humanos...")

    # 1. Cargar el PDF
    loader = PyPDFDirectoryLoader("./data")
    documentos = loader.load()
    print(f"Se cargaron {len(documentos)} páginas del documento.")

    # 2. Dividir el texto
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    textos_divididos = text_splitter.split_documents(documentos)

    # 3. Embeddings y Base de Datos Vectorial
    embeddings = CohereEmbeddings(model="embed-multilingual-v3.0")
    vectorstore = FAISS.from_documents(textos_divididos, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    # 4. Configurar el LLM de Cohere
    llm = ChatCohere(model="command-a-03-2025", temperature=0.3)

    # 5. Crear el "Cerebro" del Agente (Prompt Template)
    template = """Eres un asistente amable de Recursos Humanos de la consultora ContaGlobal.
    Usa la siguiente información del manual para responder a la pregunta del empleado.
    Si la respuesta no está en el manual, di amablemente que no tienes esa información.

    Manual (Contexto):
    {context}

    Pregunta del empleado: {pregunta}
    """
    prompt = ChatPromptTemplate.from_template(template)

    # Función auxiliar para unir los textos encontrados
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    # 6. LCEL: La forma moderna de unir todo (Retriever -> Prompt -> LLM -> Salida de texto)
    qa_chain = (
        {"context": retriever | format_docs, "pregunta": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    print("\n¡Agente listo! Escribe 'salir' para terminar la conversación.\n")

    while True:
        pregunta = input("🧑‍💻 Tu pregunta:  ")
        if pregunta.lower() in ['salir', 'exit', 'quit']:
            print("🤖 Agente: ¡Hasta luego! Que tengas un excelente día.")
            break
        
        try:
            # Invocar la cadena LCEL
            respuesta = qa_chain.invoke(pregunta)
            print(f"🤖 Agente de RRHH: {respuesta}\n")
        except Exception as e:
            print(f"Ocurrió un error: {e}")

if __name__ == "__main__":
    main()