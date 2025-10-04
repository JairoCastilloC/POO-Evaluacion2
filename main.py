# #Ejercicio_1

# from EJERCICIO1.ParcelaConRiego import ParcelaConRiego

# if __name__ == '__main__':
#     # Crear una parcela
#     parcela = ParcelaConRiego('10', 10.50, 'Trigo')
#     # Actualizar cultivo
#     parcela.actualizar_cultivo('Maz')
#     # Configurar tasa y umbral
#     parcela.configurar_tasa_lha(1500)
#     parcela.configurar_umbral_litros(2000)
#     # Cargar agua
#     parcela.cargar_agua(20000)
#     # Riego en modo estricto
#     litros_aplicados, saldo = parcela.regar_automatico('estricto')
#     print(f"Riego en modo estricto: litros aplicados = {litros_aplicados}, saldo restante = {saldo}")

#    # Desactivar parcela y tratar de regar
#     # parcela.desactivar_motivo('Mantenimiento')
#     # try:
#     #     parcela.regar_automatico('estricto')
#     # except Exception as e:
#     #     print("Error al intentar regar parcela inactiva:", e)

#     # Habilitar riego nuevamente
#     parcela.estadoriego = 'habilitado'
#     # Estado simulated for demo
#     parcela.litrosdisponibles = 3000
#     # Riego en modo parcial
#     litros_aplicados, saldo = parcela.regar_automatico('parcial')
#     print(f"Riego en modo parcial: litros aplicados = {litros_aplicados}, saldo restante = {saldo}")





# #Ejercicio_2

# from EJERCICIO2.B_Libro import Libro
# from EJERCICIO2.A_Publicacion import Publicacion

# if __name__ == '__main__':
#     # Creación de una publicación válida
#     pub = Publicacion('1', 'Don Quijote', 1605)
#     print(f"Publicacion creada: {pub.titulo} ({pub.año})")

#     # Intento de creación con año inválido
#     try:
#         pub_invalida = Publicacion('2', 'Publicacion Inválida', 1400)
#     except ValueError as e:
#         print("Error creación publicación inválida:", e)

#     # Crear libro y probar lectura y progreso
#     libro = Libro('3', 'Cien años de soledad', 1967, 500)
#     print(f"Libro creado: {libro.titulo} con {libro.paginas_totales} páginas")
#     libro.leer(120)
#     print(f"Páginas leídas: {libro.paginas_leidas}, progreso: {libro.consultar_progreso()}%")

#     # Intento de leer más páginas de las que quedan
#     try:
#         libro.leer(400)
#     except ValueError as e:
#         print("Error al leer páginas:", e)

#     # Actualizar año válido
#     libro.actualizar_año(1967)
#     print(f"Año actualizado del libro: {libro.año}")

#     # Mostrar historial de eventos
#     print("Historial de eventos en libro:")
#     for evento in libro.historialeventos:
#         print(evento)

    # # Intento ilegal de modificar páginas directas (demostración de encapsulamiento)
    # try:
    #     libro.paginas_leidas = 1000
    # except AttributeError as e:
    #     print("Error de acceso directo a páginas leídas:", e)





#EJERCICIO3

# from EJERCICIO3.Actividad import Actividad
# from EJERCICIO3.Carrera import Carrera

# if __name__ == '__main__':
#     # Crear actividad "Yoga" con duración 60 min.
#     actividad_yoga = Actividad("1", "Yoga", 60)
#     print(f"Actividad creada: {actividad_yoga.nombre} ({actividad_yoga.duracion_min} min)")

#     # Intentar crear actividad con duración 0 min → rechazo.
#     try:
#         actividad_invalida = Actividad("2", "Actividad Invalida", 0)
#     except ValueError as e:
#         print("Error creación actividad inválida:", e)

#     # Crear carrera de 10 km en 50 min.
#     carrera = Carrera("3", "Carrera 10K", 50, 10)
#     print(f"Carrera creada: {carrera.nombre} ({carrera.duracion_min} min, {carrera.distancia_km} km)")

#     # Calcular ritmo
#     ritmo = carrera.calcular_ritmo()
#     print(f"Ritmo de la carrera: {ritmo} min/km")

#     # Intentar registrar distancia -3 km → rechazo.
#     try:
#         carrera.registrar_distancia(-3)
#     except ValueError as e:
#         print("Error registro distancia inválida:", e)

#     # Actualizar duración de carrera a 55 min → cambio válido, queda en historial_eventos.
#     carrera.actualizar_duracion(55)
#     print(f"Duración actualizada de la carrera: {carrera.duracion_min} min")

#     # Todo intento de alterar distancia_km directamente debe ser imposible (error o rechazo).
#     try:
#         carrera.distancia_km = 12
#     except AttributeError as e:
#         print("Error al intentar modificar distancia_km directamente:", e)





# #Ejercicio 4

# from EJERCICIO4.Auto import Auto

# if __name__ == '__main__':
#     # Crear un auto con 5 asientos
#     auto = Auto("1", "CG1234", 1500, 5, usuario='admin')
#     print(f"Auto creado: Patente {auto.patente}, Peso {auto.pesokg} kg, Asientos {auto.cantidadasientos}")

#     # Subir personas
#     try:
#         auto.subir_persona("Juan", 30, usuario='admin')
#         auto.subir_persona("Ana", 28, usuario='admin')
#         auto.subir_persona("Carlos", 3, usuario='admin')  # Debería fallar (menor de 4 años)
#     except Exception as e:
#         print("Error al subir persona:", e)

#     try:
#         auto.subir_persona("Luis", 10, usuario='admin')  # Debería ser aceptado
#         auto.subir_persona("Marta", 8, usuario='admin')  # Debería ser aceptado
#         auto.subir_persona("Sofía", 25, usuario='admin')  # Debería fallar (no hay asientos)
#     except Exception as e:
#         print("Error al subir persona:", e)

#     print("Ocupantes actuales en el auto:")
#     for ocupante in auto.ocupantes:
#         print(f"- {ocupante[0]}, edad {ocupante[1]}")

#     # Bajar una persona
#     try:
#         auto.bajar_persona("Ana", usuario='admin')
#         print("Ana ha bajado del auto.")
#     except Exception as e:
#         print("Error al bajar persona:", e)

#     print("Ocupantes actuales en el auto después de bajar a Ana:")
#     for ocupante in auto.ocupantes:
#         print(f"- {ocupante[0]}, edad {ocupante[1]}")

#     # Mostrar historial de eventos
#     print("Historial de eventos en el auto:")
#     for evento in auto.historialeventos:
#         print(evento)    





# #Ejercicio 5

# from EJERCICIO5.CuerpoCeleste import CuerpoCeleste
# from EJERCICIO5.Planeta import Planeta

# if __name__ == '__main__':
#     print("--- Criterios de Aceptación ---")

#     # 1. Crear cuerpo celeste "Estrella X"
#     try:
#         estrella_x = CuerpoCeleste("ID-001", "Estrella X", 2e30)
#         print(f"✅ Cuerpo celeste creado: {estrella_x.nombre} con masa {estrella_x.masa_kg: .2e} kg")
#     except Exception as e:
#         print(f"❌ Error al crear Estrella X: {e}")

#     # 2. Crear planeta "Tierra" y "Marte"
#     try:
#         tierra = Planeta('ID-002', 'Tierra', 5.97e24, 6371, 149600000)
#         marte = Planeta('ID-003', 'Marte', 6.42e23, 3389, 227900000)
#         print(f"✅ Planeta creado: {tierra.nombre}")
#         print(f"✅ Planeta creado: {marte.nombre}")
#     except Exception as e:
#         print(f"❌ Error al crear los planetas: {e}")

#     # 3. Calcular densidad de la Tierra
#     densidad_tierra = tierra.calcular_densidad()
#     print(f"✅ Densidad de la Tierra: {densidad_tierra:,.2f} kg/km³ (Valor no nulo ni negativo)")

#     # 4. Comparar distancia al sol entre Tierra y Marte
#     resultado_comparacion = tierra.comparar_distancia(marte)
#     print(f"✅ Comparación de distancia: {resultado_comparacion}")

#     # 5. Intentar crear planeta con datos inválidos
#     print("\n--- Pruebas de Reglas de Negocio ---")
#     try:
#         planeta_invalido = Planeta('ID-004', 'Planeta Inválido', 1e22, 0, -100)
#     except ValueError as e:
#         print(f"✅ Rechazo de planeta inválido exitoso: {e}")

#     # 6. Actualizar masa y verificar historial
#     masa_anterior_tierra = tierra.masa_kg
#     tierra.actualizar_masa(6e24)
#     print(f"✅ Masa de la Tierra actualizada de {masa_anterior_tierra: .2e} a {tierra.masa_kg: .2e} kg.")
#     print("Historial de la Tierra después de la actualización:")
#     for evento in tierra.historial_eventos:
#         print(f"  - {evento}")

#     # 7. Intentar modificar atributos directamente (prueba de encapsulamiento)
#     try:
#         tierra.masa_kg = 7e24 # Esto debería fallar
#         print("❌ Fallo: Se permitió la modificación directa de la masa.")
#     except AttributeError as e:
#         print(f"✅ Encapsulamiento correcto. Intento de modificación directa falló: '{e}'")

#     print("\n--- Ficha de Consulta ---")
#     print(tierra.consultar_ficha())
    
