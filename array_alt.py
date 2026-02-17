class MyArray:
    """Alternate fixed-size array implementation with different API names."""

    def __init__(self, count):
        if count <= 0:
            raise ValueError("Ukuran array harus lebih dari 0")
        self._count = count
        self._buffer = [None] * count

    @property
    def length(self):
        return self._count

    def get(self, pos):
        if not 0 <= pos < self._count:
            raise IndexError("Index di luar batas")
        return self._buffer[pos]

    def put(self, pos, value):
        if not 0 <= pos < self._count:
            raise IndexError("Index di luar batas")
        self._buffer[pos] = value

    def fill_with(self, value):
        # implementasi berbeda dari sebelumnya
        i = 0
        while i < self._count:
            self._buffer[i] = value
            i += 1

    def __len__(self):
        return self._count

    def __iter__(self):
        # kembalikan iterator generator yang berbeda gaya
        for v in self._buffer:
            yield v


if __name__ == '__main__':
    a = MyArray(5)
    print("Panjang array:", len(a))

    # isi beberapa elemen
    a.put(0, 10)
    a.put(1, 20)
    a.put(2, 30)

    print("\nIsi array setelah diisi:")
    for item in a:
        print(item)

    print("\nNilai pada index 1:", a.get(1))

    a.fill_with(0)
    print("\nIsi array setelah clear:")
    for item in a:
        print(item)
