from abc import ABC, abstractmethod
from typing import Any, overload, get_overloads


class data_processor(ABC):
    def __init__(self, data_type="data", type_list=[]):
        self.data = list()
        self.data_type = data_type
        self.type_list = type_list
        print(f"\nTesting {self.data_type.capitalize()} Processor...")

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any):
        pass

    def output(self, num: int) -> tuple[int, str]:
        new_list = list()
        print(f" Extracting {num} values...")
        for i in range(num):
            print(f"{self.data_type.capitalize()} values {i}: {self.data[i]}")
            new_list.append(self.data)
        for i in range(num):
            self.data.pop(0)
        return tuple(self.data)

    def print_try_validate(self, data):
        print(f" Trying to validate input '{data}': ", end="")

    def print_validate_result(self, result):
        if(result):
            print(True)
        else:
            print(False)

    def print_ingest_exeption(self, one_data: Any):
        print(f" Test invalid ingestion of string '{one_data}' without prior validation:")
        print(f" Got exception: Improper {self.data_type} data")


class NumericProcessor(data_processor):
    def __init__(self):
        super().__init__("numeric", [list, int, float])

    @overload
    def validate(self, data: list) -> bool:
        print(f" Validate data: {data}")
        for i in range(data.count):
            self.print_try_validate(data)
            result = type(data) is int
            self.print_validate_result(result)
            if(result == False):
                return False
        return True

    @overload
    def validate(self, data: int | float) -> bool:
        self.print_try_validate(data)
        return type(data) is float
    
    def validate(self, data: list | int | float) -> bool:
        funcs = get_overloads(self.validate)

        for f, t in zip(funcs, self.type_list):
            if(type(data) is t):
                result = f(self, data)
                self.print_validate_result(result)
                return result
        
        result = False
        self.print_try_validate(data)
        self.print_validate_result(result)
        return result

    @overload
    def ingest(self, data: list):
        for i in range(len(data)):
            if ((type(data[i]) is int) or (type(data[i]) is float)):
                self.data.append(data[i])
            else:
                self.print_ingest_exeption(data[i])

    @overload
    def ingest(self, data: int | float):
        if (type(data) is (int | float)):
            self.data.append(data)
        else:
            self.print_ingest_exeption(data)

    def ingest(self, data: list | int | float):
        funcs = get_overloads(self.ingest)

        print(f" Processing data: {data}")
        for f, t in zip(funcs, self.type_list):
            if(type(data) is t):
                result = f(self, data)
                self.print_validate_result(result)
                return
        self.print_ingest_exeption(data)

class TextProcessor(data_processor):
    def __init__(self):
        super().__init__("text")
        print("Testing Text Processor...")


class LogProcessor(data_processor):
    def __init__(self):
        super().__init__("log")
        print("Testing Numeric Processor...")



def main():
    print("=== Code Nexus - Data Processor ===")
    np = NumericProcessor()
    result = np.validate(42)
    result = np.validate("Hello")
    np.ingest("foo")
    np.ingest([1,2,3,4,5])
    np.output(3)


if __name__ == "__main__":
    main()
