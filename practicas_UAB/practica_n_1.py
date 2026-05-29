print("--- Calculadora de Cadena Resuelta de Izquierda a Derecha ---")
print("Introduce los números separados por espacios y operadores (ej: 5 + 4 * 2)")

while True:
    entrada = input("\nIntroduce la operación completa: ").strip()
    
    if entrada.lower() == 'salir':
        break
    
    componentes = entrada.split()
    
    if not componentes:
        continue
        
    try:
        
        resultado = float(componentes[0])
        
        for i in range(1, len(componentes), 2):
            operador = componentes[i]
            siguiente_num = float(componentes[i+1])
            
            if operador == '+':
                resultado += siguiente_num
            elif operador == '-':
                resultado -= siguiente_num
            elif operador == '*':
                resultado *= siguiente_num
            elif operador == '/':
                if siguiente_num == 0:
                    raise ZeroDivisionError
                resultado /= siguiente_num
            else:
                print(f"Operador '{operador}' no reconocido.")
                break
                
        print(f"Resultado: {resultado}")
        
    except ZeroDivisionError:
        print("Error: División entre cero.")
    except (ValueError, IndexError):
        print("Error: Estructura de expresión inválida. Recuerda usar espacios (ej: 2 + 2).")