from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):

    def __init__(self, stream_id: str) -> None:
        self.stream_id: str = stream_id
        self.processed_count: int = 0
        self.error_count: int = 0

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(
        self,
        data_batch: List[Any],
        criteria: Optional[str] = None
    ) -> List[Any]:
        if criteria is None:
            return data_batch
        return [item for item in data_batch if criteria in str(item)]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {
            "stream_id": self.stream_id,
            "processed": self.processed_count,
            "errors": self.error_count,
        }


class SensorStream(DataStream):

    STREAM_TYPE: str = "Environmental Data"

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.readings: List[float] = []

    def process_batch(self, data_batch: List[Any]) -> str:
        try:
            temps: List[float] = []
            for item in data_batch:
                item_str: str = str(item)
                if "temp" in item_str:
                    value: float = float(item_str.split(":")[1])
                    if value >= 200:
                        raise Exception("Extreme Temperature Value!!")
                    temps.append(value)
            self.readings.extend(temps)
            self.processed_count += len(data_batch)
            avg_temp: float = sum(temps) / len(temps) if temps else 0.0
            return (
                f"{len(data_batch)} readings processed, "
                f"avg temp: {avg_temp}°C"
            )
        except Exception as e:
            self.error_count += 1
            print(f"Sensor batch error: {e}")

    def filter_data(
        self,
        data_batch: List[Any],
        criteria: Optional[str] = None
    ) -> List[Any]:
        if criteria == "high":
            alerts: List[Any] = []
            for item in data_batch:
                item_str: str = str(item)
                if "temp" in item_str:
                    try:
                        val: float = float(item_str.split(":")[1])
                        if val > 30.0:
                            alerts.append(item)
                    except (ValueError, IndexError):
                        pass
            return alerts
        return super().filter_data(data_batch, criteria)

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats: Dict[str, Union[str, int, float]] = super().get_stats()
        stats["type"] = self.STREAM_TYPE
        stats["avg_temp"] = (
            round(sum(self.readings) / len(self.readings), 2)
            if self.readings else 0.0
        )
        return stats


class TransactionStream(DataStream):

    STREAM_TYPE: str = "Financial Data"

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.net_flow: float = 0.0

    def process_batch(self, data_batch: List[Any]) -> str:
        try:
            net: float = 0.0
            for item in data_batch:
                item_str: str = str(item)
                if item_str.startswith("buy:"):
                    net -= float(item_str.split(":")[1])
                elif item_str.startswith("sell:"):
                    net += float(item_str.split(":")[1])
            self.net_flow += net
            self.processed_count += len(data_batch)
            sign: str = "+" if net >= 0 else ""
            return (
                f"{len(data_batch)} operations, "
                f"net flow: {sign}{int(net) if net == int(net) else net} units"
            )
        except Exception as e:
            self.error_count += 1
            print(f"Transaction batch error: {e}")

    def filter_data(
        self,
        data_batch: List[Any],
        criteria: Optional[str] = None
    ) -> List[Any]:
        if criteria == "large":
            large: List[Any] = []
            for item in data_batch:
                item_str: str = str(item)
                try:
                    amount: float = float(item_str.split(":")[1])
                    if amount > 100:
                        large.append(item)
                except (ValueError, IndexError):
                    pass
            return large
        return super().filter_data(data_batch, criteria)

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats: Dict[str, Union[str, int, float]] = super().get_stats()
        stats["type"] = self.STREAM_TYPE
        stats["net_flow"] = self.net_flow
        return stats


class EventStream(DataStream):

    STREAM_TYPE: str = "System Events"

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)
        self.error_events: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        try:
            errors: int = sum(
                1 for item in data_batch
                if str(item).lower() == "error"
            )
            self.error_events += errors
            self.processed_count += len(data_batch)
            return (
                f"{len(data_batch)} events, "
                f"{errors} error{'s' if errors != 1 else ''} detected"
            )
        except Exception as e:
            self.error_count += 1
            print(f"Event batch error: {e}")

    def filter_data(
        self,
        data_batch: List[Any],
        criteria: Optional[str] = None
    ) -> List[Any]:
        if criteria == "critical":
            return [
                item for item in data_batch
                if str(item).lower() in ("error", "critical")
            ]
        return super().filter_data(data_batch, criteria)

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        stats: Dict[str, Union[str, int, float]] = super().get_stats()
        stats["type"] = self.STREAM_TYPE
        stats["error_events"] = self.error_events
        return stats


class StreamProcessor:

    def __init__(self) -> None:
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        self.streams.append(stream)

    def process_all(
        self,
        batches: Dict[str, List[Any]]
    ) -> Dict[str, str]:
        results: Dict[str, str] = {}
        for stream in self.streams:
            batch: List[Any] = batches.get(stream.stream_id, [])
            try:
                results[stream.stream_id] = stream.process_batch(batch)
            except ValueError as e:
                results[stream.stream_id] = f"ERROR: {e}"
        return results

    def filter_all(
        self,
        batches: Dict[str, List[Any]],
        criteria: Optional[str] = None
    ) -> Dict[str, List[Any]]:
        filtered: Dict[str, List[Any]] = {}
        for stream in self.streams:
            batch: List[Any] = batches.get(stream.stream_id, [])
            filtered[stream.stream_id] = stream.filter_data(batch, criteria)
        return filtered


def main() -> None:
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    sensor: SensorStream = SensorStream("SENSOR_001")
    transaction: TransactionStream = TransactionStream("TRANS_001")
    event: EventStream = EventStream("EVENT_001")

    sensor_batch: List[Any] = ["temp:22.0", "humidity:65", "pressure:1013"]
    trans_batch: List[Any] = ["buy:100", "sell:150", "buy:75"]
    event_batch: List[Any] = ["login", "error", "logout"]

    print("Initializing Sensor Stream...")
    print(f"Stream ID: {sensor.stream_id}, Type: {sensor.STREAM_TYPE}")
    print(f"Processing sensor batch: {sensor_batch}")
    print(f"Sensor analysis: {sensor.process_batch(sensor_batch)}\n")

    print("Initializing Transaction Stream...")
    print(
        f"Stream ID: {transaction.stream_id}, "
        f"Type: {transaction.STREAM_TYPE}"
    )
    print(f"Processing transaction batch: {trans_batch}")
    print(f"Transaction analysis: {transaction.process_batch(trans_batch)}\n")

    print("Initializing Event Stream...")
    print(f"Stream ID: {event.stream_id}, Type: {event.STREAM_TYPE}")
    print(f"Processing event batch: {event_batch}")
    print(f"Event analysis: {event.process_batch(event_batch)}\n")

    print("=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")

    processor: StreamProcessor = StreamProcessor()
    s2: SensorStream = SensorStream("SENSOR_001")
    t2: TransactionStream = TransactionStream("TRANS_001")
    e2: EventStream = EventStream("EVENT_001")
    processor.add_stream(s2)
    processor.add_stream(t2)
    processor.add_stream(e2)

    mixed_batches: Dict[str, List[Any]] = {
        "SENSOR_001": ["temp:21.0", "humidity:70"],
        "TRANS_001": ["buy:50", "sell:200", "buy:80", "sell:90"],
        "EVENT_001": ["login", "update", "logout"],
    }

    results: Dict[str, str] = processor.process_all(mixed_batches)
    print("Batch 1 Results:")
    print(f"- Sensor data: {results['SENSOR_001']}")
    print(f"- Transaction data: {results['TRANS_001']}")
    print(f"- Event data: {results['EVENT_001']}\n")

    filter_batches: Dict[str, List[Any]] = {
        "SENSOR_001": ["temp:35.0", "temp:28.0", "humidity:60"],
        "TRANS_001": ["buy:50", "sell:200", "buy:80"],
        "EVENT_001": ["login", "error", "critical"],
    }

    s3: SensorStream = SensorStream("SENSOR_001")
    t3: TransactionStream = TransactionStream("TRANS_001")

    sensor_filtered: List[Any] = s3.filter_data(
        filter_batches["SENSOR_001"], "high"
    )
    trans_filtered: List[Any] = t3.filter_data(
        filter_batches["TRANS_001"], "large"
    )

    print("Stream filtering active: High-priority data only")
    print(
        f"Filtered results: {len(sensor_filtered)} critical sensor alerts, "
        f"{len(trans_filtered)} large "
        f"transaction{'s' if len(trans_filtered) != 1 else ''}"
    )
    print("\nAll streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
ascii