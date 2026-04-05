# ── Problem 1 — Complex Number ────────────────────────────────────────────────
class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __repr__(self):
        sign = "+" if self.imag >= 0 else "-"
        return f"{self.real} {sign} {abs(self.imag)}i"


# ── Problem 2 — Person comparison ─────────────────────────────────────────────
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __gt__(self, other):
        return self.age > other.age

    def __repr__(self):
        return f"Person({self.name}, {self.age})"


# ── Problem 4 — Vector dot product ────────────────────────────────────────────
class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __mul__(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def __repr__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"


# ── Problem 5 — Circle comparisons ────────────────────────────────────────────
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def __lt__(self, other):  return self.radius < other.radius
    def __gt__(self, other):  return self.radius > other.radius
    def __eq__(self, other):  return self.radius == other.radius
    def __ne__(self, other):  return self.radius != other.radius
    def __le__(self, other):  return self.radius <= other.radius
    def __ge__(self, other):  return self.radius >= other.radius

    def __repr__(self):
        return f"Circle(r={self.radius})"


# ── Problem 6 — 2D Point Euclidean distance ───────────────────────────────────
import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def _distance(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __lt__(self, other):  return self._distance() < other._distance()
    def __gt__(self, other):  return self._distance() > other._distance()
    def __eq__(self, other):  return self._distance() == other._distance()
    def __ne__(self, other):  return self._distance() != other._distance()
    def __le__(self, other):  return self._distance() <= other._distance()
    def __ge__(self, other):  return self._distance() >= other._distance()

    def __repr__(self):
        return f"Point({self.x}, {self.y}) dist={self._distance():.2f}"


# ── Problem 7 — Matrix multiplication ─────────────────────────────────────────
class Matrix:
    def __init__(self, data):
        self.data = data          # list of lists
        self.rows = len(data)
        self.cols = len(data[0])

    def __mul__(self, other):
        assert self.cols == other.rows, "Incompatible matrix dimensions"
        result = [[0] * other.cols for _ in range(self.rows)]
        for i in range(self.rows):
            for j in range(other.cols):
                for k in range(self.cols):
                    result[i][j] += self.data[i][k] * other.data[k][j]
        return Matrix(result)

    def __repr__(self):
        return "\n".join(str(row) for row in self.data)


# ── Quick tests ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Problem 1
    c1 = ComplexNumber(2, 3)
    c2 = ComplexNumber(1, -1)
    print(c1 + c2)   # 3 + 2i
    print(c1 - c2)   # 1 + 4i

    # Problem 2
    p1 = Person("Alice", 30, "F")
    p2 = Person("Bob", 25, "M")
    print(p1 > p2)   # True

    # Problem 4
    v1 = Vector(1, 2, 3)
    v2 = Vector(4, 5, 6)
    print(v1 * v2)   # 32

    # Problem 5
    c1 = Circle(5)
    c2 = Circle(3)
    print(c1 > c2)   # True
    print(c1 == c2)  # False

    # Problem 6
    pt1 = Point(3, 4)   # dist = 5
    pt2 = Point(1, 1)   # dist ≈ 1.41
    print(pt1 > pt2)    # True

    # Problem 7
    m1 = Matrix([[1, 2], [3, 4]])
    m2 = Matrix([[5, 6], [7, 8]])
    print(m1 * m2)   # [[19, 22], [43, 50]]
