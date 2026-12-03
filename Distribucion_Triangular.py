import numpy as np


class DistribucionTriangular:
    def __init__(self, minimo=2, moda=5, maximo=8, semilla=42):
        if not minimo < moda < maximo:
            raise ValueError("Debe cumplirse: mínimo < moda < máximo.")

        self.a = minimo
        self.c = moda
        self.b = maximo
        self.rng = np.random.default_rng(semilla)
        self.intentos = 0

    def densidad(self, x):
        """Calcula la densidad triangular en el punto x."""
        if x < self.a or x > self.b:
            return 0.0

        if x <= self.c:
            return (
                2 * (x - self.a)
                / ((self.b - self.a) * (self.c - self.a))
            )

        return (
            2 * (self.b - x)
            / ((self.b - self.a) * (self.b - self.c))
        )

    def generar(self, cantidad=10_000):
        """Genera muestras mediante aceptación y rechazo."""
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero positivo.")

        muestras = []
        self.intentos = 0

        # Altura máxima de la densidad triangular.
        altura = 2 / (self.b - self.a)

        while len(muestras) < cantidad:
            x = self.rng.uniform(self.a, self.b)
            y = self.rng.uniform(0, altura)
            self.intentos += 1

            if y <= self.densidad(x):
                muestras.append(x)

        return np.array(muestras)


if __name__ == "__main__":
    triangular = DistribucionTriangular()
    datos = triangular.generar()

    tasa = len(datos) / triangular.intentos * 100

    print("Distribución triangular")
    print("Muestras generadas:", len(datos))
    print("Primeras 10 muestras:", datos[:10])
    print("Intentos:", triangular.intentos)
    print(f"Tasa de aceptación: {tasa:.2f} %")