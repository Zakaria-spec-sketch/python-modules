from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataProcessor(ABC):

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if not isinstance(data, list) or len(data) == 0:
            return False
        return any(isinstance(item, (int, float)) for item in data)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            raise ValueError(f"Invalid numeric data: {data}")
        if isinstance(data, (int, float)):
            values = [data]
        else:
            values: List[Union[int, float]] = data
        total: float = sum(values)
        avg: float = total / len(values)
        return (
            f"Processed {len(values)} numeric values, "
            f"sum={int(total) if total == int(total) else total}, "
            f"avg={avg}"
        )

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return isinstance(data, str) and len(data) > 0

    def process(self, data: Any) -> str:
        if not self.validate(data):
            raise ValueError(f"Invalid text data: {data}")
        text: str = data
        char_count: int = len(text)
        word_count: int = len(text.split())
        return f"Processed text: {char_count} characters, {word_count} words"

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class LogProcessor(DataProcessor):

    LOG_LEVELS: List[str] = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

    def validate(self, data: Any) -> bool:
        if not isinstance(data, str):
            return False
        upper: str = data.upper()
        return any(level in upper for level in self.LOG_LEVELS)

    def process(self, data: Any) -> str:
        if not self.validate(data):
            raise ValueError(f"Invalid log entry: {data}")
        entry: str = data
        detected_level: str = "UNKNOWN"
        for level in self.LOG_LEVELS:
            if level in entry.upper():
                detected_level = level
                break
        parts: List[str] = entry.split(":", 1)
        message: str = parts[1].strip() if len(parts) > 1 else entry
        if detected_level in ("ERROR", "CRITICAL", "WARNING"):
            return f"[ALERT] {detected_level} level detected: {message}"
        return f"[{detected_level}] {detected_level} level detected: {message}"

    def format_output(self, result: str) -> str:
        return result


def run_processor(
    processor: DataProcessor,
    data: Any,
    label: str,
) -> Optional[str]:
    print(f"Initializing {label}...")
    print(f"Processing data: {data}")
    try:
        is_valid: bool = processor.validate(data)
        status: str = "verified" if is_valid else "INVALID"
        print(f"Validation: {label.split()[0]} data {status}")
        if not is_valid:
            return None
        result: str = processor.process(data)
        formatted: str = processor.format_output(result)
        print(formatted)
        return formatted
    except ValueError as exc:
        print(f"Error: {exc}")
        return None


def polymorphic_demo(
    processors: List[DataProcessor],
    datasets: List[Any],
) -> Dict[int, str]:
    results: Dict[int, str] = {}
    for i, (processor, data) in enumerate(zip(processors, datasets), start=1):
        try:
            result: str = processor.process(data)
            formatted: str = processor.format_output(result)
            results[i] = formatted
            print(f"Result {i}: {result}")
        except ValueError as exc:
            error_msg: str = f"Error on dataset {i}: {exc}"
            results[i] = error_msg
            print(error_msg)
    return results


def main() -> None:
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    numeric: NumericProcessor = NumericProcessor()
    try:
        run_processor(numeric, 11, "Numeric Processor")
    except Exception as exc:
        print("Error:", exc)
    print()

    text: TextProcessor = TextProcessor()
    try:
        run_processor(text, "Hello Nexus World", "Text Processor")
    except Exception as exc:
        print("Error:", exc)
    print()

    log: LogProcessor = LogProcessor()
    try:
        run_processor(log, "ERROR: Connection timeout", "Log Processor")
    except Exception as exc:
        print("Error:", exc)
    print()

    print("=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...\n")

    processors: List[DataProcessor] = [
        NumericProcessor(),
        TextProcessor(),
        LogProcessor(),
    ]
    datasets: List[Any] = [
        [1, 2, 3],
        "Hello Nexus",
        "INFO: System ready",
    ]
    try:
        polymorphic_demo(processors, datasets)
    except Exception as exc:
        print("Error:", exc)
    print("\nFoundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("Error:", exc)
