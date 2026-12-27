from abc import ABC, abstractmethod
from typing import Any, overload, get_overloads


class DataProcessor(ABC):
    def __init__(self, data_type="data", type_list=[], print_string="values"):
        self.data = list()
        self.data_type = data_type
        self.type_list = type_list
        self.print_string = print_string
        print(f"\nTesting {self.data_type.capitalize()} Processor...")

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any):
        pass

    def _validate_core(self, data: Any) -> bool:
        funcs = get_overloads(self.validate)

        for f, t in zip(funcs, self.type_list):
            if (type(data) is t):
                result = f(self, data)
                self.print_validate_result(result)
                return result

        result = False
        self.print_try_validate(data)
        self.print_validate_result(result)
        return result

    def _ingest_core(self, data):
        funcs = get_overloads(self.ingest)

        print(f" Processing data: {data}")
        for f, t in zip(funcs, self.type_list):
            if (type(data) is t):
                f(self, data)
                return
        self.print_ingest_exeption(data)

    def output(self, num: int) -> tuple[int, str]:
        new_list = list()
        print(f" Extracting {num} values...")
        for i in range(num):
            print(f" {self.data_type.capitalize()}", end="")
            print(f" {self.print_string} {i}:", end="")
            print(f" {self.data[i]}")
            new_list.append(self.data)
        for i in range(num):
            self.data.pop(0)
        return tuple(self.data)

    def print_try_validate(self, data):
        print(f" Trying to validate input '{data}': ", end="")

    def print_validate_result(self, result):
        if (result):
            print(True)
        else:
            print(False)

    def print_ingest_exeption(self, one_data: Any):
        print(
            f" Test invalid ingestion of string '{one_data}' \
                without prior validation:")
        print(f" Got exception: Improper {self.data_type} data")


class NumericProcessor(DataProcessor):
    def __init__(self):
        super().__init__("numeric", [list, int, float])

    @overload
    def validate(self, data: list) -> bool:
        result = False
        print(f" Validate data: {data}")
        for i in range(len(data)):
            self.print_try_validate(data[i])
            result = type(data) is str
            self.print_validate_result(result)
            if (result is False):
                return False
        return True

    @overload
    def validate(self, data: int) -> bool:
        self.print_try_validate(data)
        return type(data) is int

    @overload
    def validate(self, data: float) -> bool:
        self.print_try_validate(data)
        return type(data) is float

    def validate(self, data: list | int | float) -> bool:
        result = self._validate_core(data)
        return result

    @overload
    def ingest(self, data: list):
        for i in range(len(data)):
            if ((type(data[i]) is int) or (type(data[i]) is float)):
                self.data.append(data[i])
            else:
                self.print_ingest_exeption(data[i])

    @overload
    def ingest(self, data: int):
        if (type(data) is int):
            self.data.append(data)
        else:
            self.print_ingest_exeption(data)

    @overload
    def ingest(self, data: float):
        if (type(data) is float):
            self.data.append(data)
        else:
            self.print_ingest_exeption(data)

    def ingest(self, data: list | int | float):
        self._ingest_core(data)


class TextProcessor(DataProcessor):
    def __init__(self):
        super().__init__("text", [list, str])

    @overload
    def validate(self, data: list) -> bool:
        result = False
        print(f" Validate data: {data}")
        for i in range(len(data)):
            self.print_try_validate(data)
            result = type(data) is int
            self.print_validate_result(result)
            if (result is False):
                return False
        return True

    @overload
    def validate(self, data: str) -> bool:
        self.print_try_validate(data)
        return type(data) is str

    def validate(self, data: list | str) -> bool:
        result = self._validate_core(data)
        return result

    @overload
    def ingest(self, data: list):
        for i in range(len(data)):
            if (type(data[i]) is str):
                self.data.append(data[i])
            else:
                self.print_ingest_exeption(data[i])

    @overload
    def ingest(self, data: str):
        if (type(data) is str):
            self.data.append(data)
        else:
            self.print_ingest_exeption(data)

    def ingest(self, data: list | str):
        self._ingest_core(data)


class LogProcessor(DataProcessor):
    def __init__(self):
        super().__init__("log", [list], print_string="entry")

    @overload
    def validate(self, data: list) -> bool:
        result = False
        print(f" Validate data: {data}")
        for i in range(len(data)):
            result = self.validate_dict(data[i])
            if (result is False):
                return False
        return True

    def validate_dict(self, data: dict) -> bool:
        for key in data.keys():
            self.print_try_validate(data[key])
            result = False
            if ((type(key) is str) and (type(data[key]) is str)):
                result = type(data[key]) is str
                self.print_validate_result(result)
            if (result is False):
                return False
        return True

    def validate(self, data: list | dict) -> bool:
        result = self._validate_core(data)
        return result

    @overload
    def ingest(self, data: list):
        for i in range(len(data)):
            if (type(data[i]) is dict):
                self.ingest_dict(data[i])
            else:
                self.print_ingest_exeption(data[i])

    def ingest_dict(self, data: dict):
        keys = ["log_level", "log_message"]
        if ((type(data[keys[0]]) is str) and (type(data[keys[1]]) is str)):
            self.data.append(f"{data[keys[0]]}: {data[keys[1]]}")
        else:
            self.print_ingest_exeption(data)

    def ingest(self, data: list | dict):
        if (type(data) is list):
            self._ingest_core(data)
        elif (type(data) is dict):
            self.ingest_dict(data)


def main():
    print("=== Code Nexus - Data Processor ===")
    np = NumericProcessor()
    np.validate(42)
    np.validate("Hello")
    np.ingest("foo")
    np.ingest([1, 2, 3, 4, 5])
    np.output(3)

    tp = TextProcessor()
    tp.validate(42)
    tp.ingest(["Hello", "Nexus", "World"])
    tp.output(1)

    tp = LogProcessor()
    tp.validate("Hello")
    keys = ["log_level", "log_message"]
    dictionary = [{keys[0]: "NOTICE", keys[1]: "Connection to server"},
                  {keys[0]: "ERROR", keys[1]: "Unauthorized access!!"}]
    tp.ingest(dictionary)
    tp.output(2)


if __name__ == "__main__":
    main()
