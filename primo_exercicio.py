# Determinar se um número é primo
def eh_primo (n):
    """Retorna True se n for primo, False caso contrário."""
    if n < 2:
         return False
    for i in range (2, n):
        if n % i == 0:
            return False
    return True 
print (eh_primo (1)) 
print (eh_primo (2)) 
print (eh_primo (3)) 
print (eh_primo (4)) 
print (eh_primo (17)) 
print (eh_primo (18)) 
