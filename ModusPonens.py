# Modus Ponens: Si P → Q y P es verdadero, entonces Q es verdadero

P = True   # Está lloviendo
Q = False  # La calle está mojada (inicialmente desconocido)

if P:  # Si P es verdadero
    Q = True

print("Está lloviendo:", P)
print("La calle está mojada:", Q)
