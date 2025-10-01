# Sistema de votación interactivo con partidos personalizados

# Partidos disponibles
partidos = {
    "PDOCAO": "Partido de Obsesionadas con Amancio Ortega",
    "CPA": "Código Putas Amantes",
    "PAFDC": "Partido a Favor de Chonis",
    "CDFDI": "Club de Fans de Ylenia",
    "FDRC": "Fans de Rodrigo Carrillo"
}

# Mostrar partidos
print("Bienvenidos al sistema de votación 🗳️")
print("Partidos disponibles:\n")
for sigla, nombre in partidos.items():
    print(f"{sigla} → {nombre}")

# Registro de votos
votos = []
num_votantes = int(input("\n¿Cuántas personas van a votar? "))

for i in range(num_votantes):
    voto = input(f"\nVotante {i+1}, introduce la sigla de tu partido elegido: ").upper()
    if voto in partidos:
        votos.append(voto)
        print(f"✔️ Voto registrado para {partidos[voto]}")
    else:
        print("❌ Partido no válido, voto anulado.")

# Contar los votos
resultados = {partido: votos.count(partido) for partido in partidos}

# Determinar el/los ganador(es)
max_votos = max(resultados.values())
ganadores = [partido for partido, total in resultados.items() if total == max_votos]

# Mostrar resultados finales
print("\n📊 Resultados de la votación:\n")
for partido, total in resultados.items():
    print(f"{partido} ({partidos[partido]}): {total} votos")

if len(ganadores) == 1:
    print(f"\n🎉 El ganador es: {ganadores[0]} ({partidos[ganadores[0]]}) con {max_votos} votos")
else:
    print(f"\n🤝 Empate entre: {', '.join(ganadores)} con {max_votos} votos")
