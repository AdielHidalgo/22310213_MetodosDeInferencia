# Modus Tollens: Si P → Q y Q es falso, entonces P es falso

P = True   # Está lloviendo (hipótesis inicial)
Q = False  # La calle NO está mojada

if not Q:  # Si Q es falso
    P = False  # Entonces P también debe ser falso

print("Está lloviendo:", P)
print("La calle está mojada:", Q)
