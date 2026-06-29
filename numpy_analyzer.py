import numpy as np

class DataAnalytics:

    total_arrays = 0

    def __init__(self):
        self.array = None

    @classmethod
    def project_name(cls):
        print("Welcome to the Numpy Analyzer")

    @staticmethod
    def line():
        print("=" * 50)

    def __input_array(self, size):
        data = list(map(int, input(f"Enter {size} elements separated by space: ").split()))
        while len(data) != size:
            print("Wrong number of elements! Try again.")
            data = list(map(int, input(f"Enter {size} elements: ").split()))
        return data

    def create_array(self):
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        choice = int(input("Select the type of array to create: "))

        if choice == 1:
            n = int(input("Enter number of elements: "))
            data = self.__input_array(n)
            self.array = np.array(data)

        elif choice == 2:
            r = int(input("Enter the number of rows: "))
            c = int(input("Enter the number of columns: "))
            data = self.__input_array(r * c)
            self.array = np.array(data).reshape(r, c)

        elif choice == 3:
            x = int(input("Enter first dimension: "))
            y = int(input("Enter second dimension: "))
            z = int(input("Enter third dimension: "))
            data = self.__input_array(x * y * z)
            self.array = np.array(data).reshape(x, y, z)

        else:
            print("Invalid Choice")
            return

        DataAnalytics.total_arrays += 1

        print("\nArray Created Successfully")
        print(self.array)
        self.indexing_slicing()

    def indexing_slicing(self):

        if self.array is None:
            print("Create array first.")
            return

        print("\n1. Indexing")
        print("2. Slicing")
        print("3.Go Back")

        ch = int(input("Enter choice: "))

        if ch == 1:

            if self.array.ndim == 1:
                index = int(input("Enter index: "))
                try:
                 print(self.array[index])
                except IndexError:
                 print("Invalid Index!")

            elif self.array.ndim == 2:
                r = int(input("Enter row index: "))
                c = int(input("Enter column index: "))
                try:
                 print("Element:", self.array[r][c])
                except IndexError:
                 print("Invalid Index!")

            else:
                x = int(input("Enter First index: "))
                y = int(input("Enter Second index: "))
                z = int(input("Enter Third index: "))
                try:
                 print("Element:", self.array[x][y][z])
                except IndexError:
                 print("Invalid Index!")

        elif ch == 2:

            if self.array.ndim == 1:
                s = int(input("Enter the row range(start:end): "))
                e = int(input("Enter the Column range(start:end): "))
                print(self.array[s:e])

            elif self.array.ndim == 2:
                rs = int(input("Row Start: "))
                re = int(input("Row End: "))
                cs = int(input("Column Start: "))
                ce = int(input("Column End: "))
                print(self.array[rs:re, cs:ce])
        elif ch == 3:
            return
        else:
                print(self.array[:])

    def mathematical_operations(self):

        if self.array is None:
            print("Create array first.")
            return

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        ch = int(input("Enter choice: "))

        size = self.array.size

        data = list(map(int, input(f"Enter {size} elements: ").split()))

        arr2 = np.array(data).reshape(self.array.shape)

        if ch == 1:
            print("\nOriginal Array:")
            print(self.array)

            print("Second Array:")
            print(arr2)

            print("\nResult of Addition:")
            print(self.array + arr2)

        elif ch == 2:
            print("\nOriginal Array:")
            print(self.array)

            print("Second Array:")
            print(arr2)

            print("\nResult of Subtraction:")
            print(self.array - arr2)

        elif ch == 3:
            print("\nOriginal Array:")
            print(self.array)

            print("Second Array:")
            print(arr2)

            print("\nResult of Multiplication:")
            print(self.array * arr2)

        elif ch == 4:
            print("\nOriginal Array:")
            print(self.array)

            print("Second Array:")
            print(arr2)

            print("\nResult of Division:")
            print(self.array/arr2)
        else:
                print("Only for 2D array")
    def combine_split_arrays(self):

        if self.array is None:
            print("Create array first.")
            return

        print("\n1. Combine Arrays")
        print("2. Split Array")

        ch = int(input("choose an option: "))

        if ch == 1:

            size = self.array.size
            data = list(map(int, input(f"Enter {size} elements: ").split()))

            arr2 = np.array(data).reshape(self.array.shape)

            print("\n1. Vertical Stack")
            print("2. Horizontal Stack")

            option = int(input("Enter choice: "))

            if option == 1:
                print(np.vstack((self.array, arr2)))
            else:
                print(np.hstack((self.array, arr2)))

        elif ch == 2:

            parts = int(input("How many parts: "))

            try:
                result = np.array_split(self.array, parts)
                for i in result:
                    print(i)
            except:
                print("Cannot split array.")

    def search_sort_filter(self):

        if self.array is None:
            print("Create array first.")
            return

        print("\n1. Search a value")
        print("2. Sort the array")
        print("3. Filter Values")

        ch = int(input("Choose an option: "))

        if ch == 1:

            value = int(input("Enter value to search: "))

            index = np.where(self.array == value)

            if len(index[0]) == 0:
                print("Value not found.")
            else:
                print("Found at:", index)

        elif ch == 2:

            print(np.sort(self.array))

        elif ch == 3:

            value = int(input("Show elements greater than: "))
            print(self.array[self.array > value])

    def aggregate_statistics(self):

        if self.array is None:
            print("Create array first.")
            return

        print("\n1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")

        ch = int(input("Choose an aggregate/statistical operation: "))

        if ch == 1:
            print("Sum =", np.sum(self.array))

        elif ch == 2:
            print("Mean =", np.mean(self.array))

        elif ch == 3:
            print("Median =", np.median(self.array))

        elif ch == 4:
            print("Standard Deviation =", np.std(self.array))

        elif ch == 5:
            print("Variance =", np.var(self.array))

        else:
                print("Correlation available only for 1D arrays.")

if __name__ == "__main__":

    obj = DataAnalytics()

    obj.project_name()
    DataAnalytics.line()

    while True:

        print("Choose an option:")
        print("1. Create a Numpy Array")
        print("2. Perform Mathematical Operations")
        print("3. Combine or Split Arrays")
        print("4. Search,Sort or Filter Arrays")
        print("5. Compute Aggregates & Statistics")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            obj.create_array()

        elif choice == 2:
            obj.mathematical_operations()

        elif choice == 3:
            obj.combine_split_arrays()

        elif choice == 4:
            obj.search_sort_filter()

        elif choice == 5:
            obj.aggregate_statistics()

        elif choice == 6:
            print("\nThank You for using NumPy Analyzer.")
            break

        else:
            print("Invalid Choice")