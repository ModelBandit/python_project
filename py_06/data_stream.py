from abc import ABC, abstractmethod
from typing import Any, overload, get_overloads


class DataProcessor(ABC):
    def __init__(self, data_type="data", type_list=[], print_string="values"):
        self.data = list()
        self.data_type = data_type
        self.type_list = type_list
        self.print_string = print_string

    def notificate_init(self):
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

        # print(f" Processing data: {data}")
        for f, t in zip(funcs, self.type_list):
            if (type(data) is t):
                f(self, data)
                return
        self.print_ingest_exeption(data)

    def output(self, num: int) -> tuple[int, str]:
        new_list = list()
        self.print_stats(num)
        # print(f" Extracting {num} values...")
        for i in range(num):
            # print(f" {self.data_type.capitalize()}", end="")
            # print(f" {self.print_string} {i}:", end="")
            # print(f" {self.data[i]}")
            new_list.append(self.data)
        for i in range(num):
            self.data.pop(0)
        return tuple(self.data)

    def print_stats(self, output: int):
        print(f"{self.data_type.capitalize()} Processor: ", end="")
        print(f"total {len(self.data)} items processed, ", end="")
        print(f"remaining {len(self.data) - output} one processor")
        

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

class DataStream:
    def __init__(self):
        self.procs = list[DataProcessor]()
        print(f"Initialize Data Stream...")

    def register_processor(self, proc: DataProcessor) -> None:
        if(type(proc) is NumericProcessor):
            print("Registering Numeric Processor")
        self.procs.append(proc)
    
    def process_list_stream(self, stream: list[Any]) -> None:
        for i in range(len(stream)):
            if((type(stream[i]) is int) or (type(stream[i]) is float)):
                self.procs[0].ingest(stream[i])


    def process_stream(self, stream: list[Any]) -> None:
        print("Send first batch of data on stream:", end="")
        print(stream)
        for i in range(len(stream)):
            if((type(stream[i]) is int) or (type(stream[i]) is float)):
                self.procs[0].ingest(stream[i])
            elif((type(stream[i]) is list) and (type(stream[i][0]) is int) or (type(stream[i][0]) is float)):
                self.process_list_stream(stream[i])
            else:
                print("DataStream error - ", end="")
                print("Can't process element in stream: ", end="")
                print(f"{stream[i]}")

    def print_process_stats(self) -> None:
        print("== DataStream statistics ==")

        if(len(self.procs) < 1):
            print("No processor found, no data")

        for proc in self.procs:
            proc.print_stats(0)

def build_dict(level: str, msg: str):
    src = dict()
    src['log_level'] = level
    src['log_message'] = msg
    return src

def main():
    print("=== Code Nexus - Data stream ===\n")
    procs = DataStream()
    procs.print_process_stats()
    procs.register_processor(NumericProcessor())

    data = []
    data.append('Hello world')
    data.append([3.14, -1, 2.71])
    data.append([])
    d_dict = build_dict('WARNING', 'Telnet access! Use ssh instead')
    data[2].append(d_dict)
    d_dict = build_dict('INFO', 'User wil isconnected')
    data[2].append(d_dict)
    data.append(42)
    data.append(['Hi', 'five'])
    procs.process_stream(data)
    procs.print_process_stats()
            

if __name__ == "__main__":
    main()
