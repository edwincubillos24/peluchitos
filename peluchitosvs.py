# Peluchitos.com: Le empresa peluchitos.com requiere un programa que le permita calcular 
# el precio total del producto a comprar teniendo en cuenta que se debe solicitar el 
# nombre del peluche, la cantidad a comprar y el precio individual, al precio total 
# hay que calcularle el IVA del 19 %.
# Si el cliente compra más de 20 peluches tendrá un descuento del 15 %.
# Si compra entre 11 y 20 peluches el descuento es del 10%.
# Si compra entre 5 y 10 peluches el descuento es del 5%

print("\n********************* Tienda Peluchitos.com**********************")
nombre_peluche = input("\nDigite el nombre del peluche: ")
cantidad = int(input("Digite la cantidad del peluche: "))
precio_individual = int(input("Digite el precio individual: "))
IVA = 0.19

precio_total = precio_individual * cantidad
print("El precio total sin iva es: $", precio_total)

if cantidad > 20:
    descuento = precio_total * 0.15
if cantidad >= 11 and cantidad <= 20:
    descuento = precio_total * 0.1
if cantidad >= 5 and cantidad <= 10:
    descuento = precio_total * 0.05
if cantidad < 5:
    descuento = 0

if cantidad > 20:
    descuento = precio_total * 0.15
elif cantidad >= 11 and cantidad <= 20:
    descuento = precio_total * 0.1
elif cantidad >= 5 and cantidad <= 10:
    descuento = precio_total * 0.05
else:
    descuento = 0

print("Su descuento es de: $", descuento)

valor_iva = (precio_total - descuento) * IVA
print("El valor del iva es: $", valor_iva)

precio_total_con_iva = precio_total - descuento + valor_iva
print("El valor total a pagar es de $:",precio_total_con_iva)



