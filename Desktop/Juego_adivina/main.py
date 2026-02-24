print ("🎮Trivia Game🎮")
print ("Bienvenido al Juego de Trivia sobre cultura general! ¡Pon a prueba tus conocimientos y diviértete jugando!")
print ("¡Comencemos!")
puntaje = 0
print ("Pregunta 1: ¿Cuál es la capital de Tokio?")
print ("a) Seul")
print ("b) Tokio")
print ("c) Pekín")
respuesta1 = input("Tu respuesta: ")
if respuesta1 == "b":
    print ("¡Correctooo! La capital de Japón es Tokio.")
    puntaje += 10
else:
    print ("¡Incorrecto! La capital de Japón es Tokio.")
print ("Pregunta 2: Qué pais tiene más islas en el mundo?")
print ("a) Filipinas")
print ("b) Indonesia")
print ("c) Suecia")
respuesta2 = input("Tu respuesta: ")
if respuesta2 == "c":
    print ("¡Correctooo! El país con más islas en el mundo es Suecia.")
    puntaje += 15
else:
    print ("¡Incorrecto! El país con más islas en el mundo es Suecia.")
