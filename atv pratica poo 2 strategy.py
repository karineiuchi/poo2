from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data):
        pass

class BubbleSort(SortStrategy):
    def sort(self, data):
        n = len(data)
        for i in range(n):
            for j in range(0, n-i-1):
                if data[j] > data[j+1]:
                    data[j], data[j+1] = data[j+1], data[j]
        return data

class InsertionSort(SortStrategy):
    def sort(self, data):
        for i in range(1, len(data)):
            key = data[i]
            j = i-1
            while j >= 0 and key < data[j]:
                data[j + 1] = data[j]
                j -= 1
            data[j + 1] = key
        return data

class MergeSort(SortStrategy):
    def sort(self, data):
        if len(data) > 1:
            mid = len(data) // 2
            left_half = data[:mid]
            right_half = data[mid:]

            self.sort(left_half)
            self.sort(right_half)

            i = j = k = 0

            while i < len(left_half) and j < len(right_half):
                if left_half[i] < right_half[j]:
                    data[k] = left_half[i]
                    i += 1
                else:
                    data[k] = right_half[j]
                    j += 1
                k += 1

            while i < len(left_half):
                data[k] = left_half[i]
                i += 1
                k += 1

            while j < len(right_half):
                data[k] = right_half[j]
                j += 1
                k += 1

        return data

class QuickSort(SortStrategy):
    def sort(self, data):
        if len(data) <= 1:
            return data
        pivot = data[len(data) // 2]
        left = [x for x in data if x < pivot]
        middle = [x for x in data if x == pivot]
        right = [x for x in data if x > pivot]
        return self.sort(left) + middle + self.sort(right)

class SortContext:
    def __init__(self, strategy: SortStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: SortStrategy):
        self._strategy = strategy

    def sort(self, data):
        return self._strategy.sort(data)

# Exemplo de uso
if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]

    context = SortContext(BubbleSort())
    print("Bubble Sort:", context.sort(data.copy()))

    context.set_strategy(InsertionSort())
    print("Insertion Sort:", context.sort(data.copy()))

    context.set_strategy(MergeSort())
    print("Merge Sort:", context.sort(data.copy()))

    context.set_strategy(QuickSort())
    print("Quick Sort:", context.sort(data.copy()))

class Character:
    def __init__(self, name):
        self.name = name
        self.weapon = None

    def atribuiArma(self, weapon):
        self.weapon = weapon
        print(f"{self.name} agora tem a arma: {self.weapon}")

hero = Character("Hero")
hero.atribuiArma("Espada")
