class calculator:
    'Construct a calculator'

    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        r = 0
        for i in range(len(V1)):
            r += V1[i] * V2[i]
        print(f"Dot product is: {r}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
        r = [float(x + y) for x, y in zip(V1, V2)]
        print(f"Add Vector is: {r}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        r = [float(x - y) for x, y in zip(V1, V2)]
        print(f"Sous Vector is: {r}")
