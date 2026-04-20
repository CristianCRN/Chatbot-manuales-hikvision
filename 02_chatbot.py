from chatbot_core import crear_chatbot

chain, retriever = crear_chatbot()
print("Chatbot listo. Escribe 'salir' para terminar.\n")

while True:
    pregunta = input("Tu pregunta: ").strip()
    if pregunta.lower() == "salir":
        break
    if not pregunta:
        continue
    
    respuesta = chain.invoke(pregunta)
    docs = retriever.invoke(pregunta)
    
    print(f"\nRespuesta:\n{respuesta}")
    fuentes = set(
        f"{d.metadata.get('source')} (página {d.metadata.get('page')})" 
        for d in docs
    )
    for f in fuentes:
        print(f"  - {f}")
    print("\n" + "="*50 + "\n")