nota = float(input("Ingrese la nota final (0-20): "))
if nota < 0 or nota > 20:
    print("Nota fuera de rango")
else:
    if nota >= 18:
        categoria = "Sobresaliente"
    elif nota >= 16:
        categoria = "Muy bueno"
    elif nota >= 14:
        categoria = "Bueno"
    elif nota >= 12:
        categoria = "Suficiente"
    else:
        categoria = "Insuficiente"
    print(f"Categoría: {categoria}")
    if categoria == "Insuficiente" and nota < 8:
        print("Debe asistir a tutorías obligatorias")
    if categoria == "Sobresaliente" and nota >= 19.5:
        print("Candidato a mención de honor")
        
    
                                                                                            