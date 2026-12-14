def limitar_valor(maximo):      
    def decorador(funcion):    
        def wrapper(*args, **kwargs):
            resultado = funcion(*args, **kwargs)    
            if resultado > maximo:            
                return  maximo                   
            return resultado 
        return wrapper                        
    return decorador


@limitar_valor(100)
def multiplicar(a, b):
    return a * b

print(multiplicar(5, 10))   
print(multiplicar(50, 20))



#Ejercicio de cache
memoria = {} 

def cache(funcion):                   
    def wrapper(*args):
        if args in memoria:                
            print("Desde la caché")
            return memoria[args]
        print("Calculando...")
        resultado = funcion(*args)
        memoria[args] = resultado                 
        return resultado
    return wrapper


@cache
def sumar(a, b):
    return a + b


print(sumar(1, 2))   
print(sumar(1, 2))   
print(sumar(5, 10))  