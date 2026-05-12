import yfinance as yf
import matplotlib.pyplot as plt

# Acción a analizar
ticker = input("Enter stock ticker: ").upper()

# Descargar datos
stock = yf.Ticker(ticker)
data = stock.history(period="3mo")

# Crear promedio móvil de 10 días
data["MA10"] = data["Close"].rolling(window=10).mean()

# Precio inicial y final
precio_inicial = data["Close"].iloc[0]
precio_final = data["Close"].iloc[-1]

# Rendimiento
rendimiento = ((precio_final - precio_inicial) / precio_inicial) * 100
# Volatilidad
volatilidad = data["Close"].pct_change().std() * 100
# Mostrar análisis
print(f"=== INVESTMENT ANALYSIS FOR {ticker} ===")
print(f"Precio inicial: ${precio_inicial:.2f}")
print(f"Precio final: ${precio_final:.2f}")
print(f"Rendimiento trimestral: {rendimiento:.2f}%")
print(f"Volatilidad: {volatilidad:.2f}%")
# Interpretación automática
print("\n=== INTERPRETATION ===")

if rendimiento > 15:
    print("Strong bullish momentum detected.")
elif rendimiento > 0:
    print("Moderate positive trend.")
else:
    print("Negative performance during the last quarter.")

# Señal técnica
ultimo_precio = data["Close"].iloc[-1]
ultima_ma10 = data["MA10"].iloc[-1]
# Riesgo
print("\n=== RISK ANALYSIS ===")

if volatilidad < 2:
    print("Low Risk Stock.")
elif volatilidad < 4:
    print("Moderate Risk Stock.")
else:
    print("High Risk Stock.")
print("\n=== TECHNICAL SIGNAL ===")

if ultimo_precio > ultima_ma10:
    print("Price is above MA10 → bullish signal.")
else:
    print("Price is below MA10 → bearish signal.")

# Crear gráfico profesional
plt.figure(figsize=(12, 6))

# Precio
plt.plot(data.index, data["Close"], label="Close Price")

# Promedio móvil
plt.plot(data.index, data["MA10"], label="MA10")

plt.title(f"{ticker} Stock Analysis")
plt.xlabel("Date")
plt.ylabel("Price")

plt.xticks(rotation=45)

# Leyenda
plt.legend()

plt.tight_layout()

# Guardar gráfico
plt.savefig("stock_chart.png")

print("\nGráfico guardado como stock_chart.png")