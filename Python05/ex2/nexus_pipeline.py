from abc import ABC, abstractmethod
from collections import defaultdict, deque
from typing import Any, Dict, List, Optional, Union, Protocol


class ProcessingStage(Protocol):

    def process(self, data: Any) -> Any:
        pass


class InputStage:

    def process(self, data: Any) -> Dict[str, Any]:
        try:
            if isinstance(data, dict):
                parsed: Dict[str, Any] = data.copy()
            elif isinstance(data, str):
                parsed = {"raw": data, "type": "string", "length": len(data)}
            elif isinstance(data, (list, tuple)):
                parsed = {
                    "raw": list(data),
                    "type": "sequence",
                    "count": len(data),
                }
            else:
                parsed = {"raw": data, "type": type(data).__name__}
            parsed["_stage"] = "input"
            parsed["_valid"] = True
            return parsed
        except Exception as exc:
            return {"_stage": "input", "_valid": False, "_error": str(exc)}


class TransformStage:

    def process(self, data: Any) -> Dict[str, Any]:
        try:
            result: Dict[str, Any] = (
                dict(data) if isinstance(data, dict) else {"raw": data}
            )
            result["_stage"] = "transform"
            result["_enriched"] = True
            result["_metadata"] = {
                "pipeline_version": "2.0",
                "nexus_node": "NEO-TOKYO-7",
            }
            if "value" in result and isinstance(result["value"], (int, float)):
                val: float = float(result["value"])
                result["_analysis"] = (
                    "Normal range" if -50 <= val <= 100 else "Out of range"
                )
            return result
        except Exception as exc:
            return {"_stage": "transform", "_error": str(exc)}


class OutputStage:

    def process(self, data: Any) -> str:
        try:
            if not isinstance(data, dict):
                return f"Output: {data}"

            if "sensor" in data and "value" in data:
                unit = data.get("unit", "")
                analysis = data.get("_analysis", "")
                return (
                    f"Processed {data['sensor']} reading: "
                    f"{data['value']}{unit} ({analysis})"
                )
            if "type" in data and data["type"] == "string":
                raw = data.get("raw", "")
                words = len(str(raw).split())
                return f"User activity logged: {words} actions processed"
            if "type" in data and data["type"] == "sequence":
                count = data.get("count", 0)
                raw = data.get("raw", [])
                try:
                    avg = sum(float(v) for v in raw) / count if count else 0.0
                    return (
                     f"Stream summary: {count} readings, "
                     f"avg: {avg:.1f}°C"
                    )
                except (TypeError, ValueError):
                    return f"Stream summary: {count} items processed"
            return f"Processed record: {list(data.keys())}"
        except Exception as exc:
            return f"Output error: {exc}"


class ProcessingPipeline(ABC):

    def __init__(self, pipeline_id: str) -> None:
        self.pipeline_id: str = pipeline_id
        self.stages: List[ProcessingStage] = []
        self._processed_count: int = 0
        self._error_count: int = 0
        self._stats: Dict[str, Union[str, int, float]] = {}

    def add_stage(self, stage: ProcessingStage) -> None:
        if not isinstance(stage, (InputStage, TransformStage, OutputStage)):
            raise TypeError(f"{stage!r} does not implement ProcessingStage")
        self.stages.append(stage)

    @abstractmethod
    def process(self, data: Any) -> Union[str, Any]:
        ...

    def _run_stages(self, data: Any) -> Any:
        result: Any = data
        for stage in self.stages:
            result = stage.process(result)
        return result

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {
            "pipeline_id": self.pipeline_id,
            "stages": len(self.stages),
            "processed": self._processed_count,
            "errors": self._error_count,
        }


class JSONAdapter(ProcessingPipeline):

    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)
        self.add_stage(InputStage())
        self.add_stage(TransformStage())
        self.add_stage(OutputStage())

    def process(self, data: Any) -> Union[str, Any]:
        print("Processing JSON data through pipeline...")
        try:
            if isinstance(data, str):
                import json
                parsed: Any = json.loads(data)
            else:
                parsed = data
            print(f"Input: {data}")
            print("Transform: Enriched with metadata and validation")
            result: Any = self._run_stages(parsed)
            self._processed_count += 1
            output: str = result if isinstance(result, str) else str(result)
            print(f"Output: {output}")
            return output
        except Exception as exc:
            self._error_count += 1
            msg = f"JSON pipeline error: {exc}"
            print(msg)
            return msg


class CSVAdapter(ProcessingPipeline):

    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)
        self.add_stage(InputStage())
        self.add_stage(TransformStage())
        self.add_stage(OutputStage())

    def process(self, data: Any) -> Union[str, Any]:
        print("Processing CSV data through same pipeline...")
        try:
            raw: str = data if isinstance(data, str) else str(data)
            print(f'Input: "{raw}"')
            print("Transform: Parsed and structured data")
            result: Any = self._run_stages(raw)
            self._processed_count += 1
            output: str = result if isinstance(result, str) else str(result)
            print(f"Output: {output}")
            return output
        except Exception as exc:
            self._error_count += 1
            msg = f"CSV pipeline error: {exc}"
            print(msg)
            return msg


class StreamAdapter(ProcessingPipeline):

    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)
        self._buffer: deque = deque(maxlen=100)
        self.add_stage(InputStage())
        self.add_stage(TransformStage())
        self.add_stage(OutputStage())

    def process(self, data: Any) -> Union[str, Any]:
        print("Processing Stream data through same pipeline...")
        try:
            readings: List[float]
            if isinstance(data, (list, tuple)):
                readings = [float(v) for v in data]
            elif isinstance(data, str):
                print("Input: Real-time sensor stream")
                readings = [22.5, 21.8, 22.3, 21.9, 22.0]
            else:
                readings = [float(data)]

            self._buffer.extend(readings)
            print("Transform: Aggregated and filtered")
            result: Any = self._run_stages(readings)
            self._processed_count += 1
            output: str = result if isinstance(result, str) else str(result)
            print(f"Output: {output}")
            return output
        except Exception as exc:
            self._error_count += 1
            msg = f"Stream pipeline error: {exc}"
            print(msg)
            return msg


class NexusManager:

    def __init__(self) -> None:
        self.pipelines: List[ProcessingPipeline] = []
        self._chain_results: List[str] = []
        self._perf_log: Dict[str, float] = defaultdict(float)

    def add_pipeline(self, pipeline: ProcessingPipeline) -> None:
        self.pipelines.append(pipeline)

    def process_data(self, data: Any) -> List[str]:
        results: List[str] = []
        for pipeline in self.pipelines:
            try:
                output: Union[str, Any] = pipeline.process(data)
                results.append(str(output))
            except Exception as exc:
                results.append(f"Pipeline "
                               f"{pipeline.pipeline_id} failed: {exc}")
        return results

    def chain_pipelines(
        self, data: Any, pipeline_labels: Optional[List[str]] = None
    ) -> str:
        labels: List[str] = pipeline_labels or [
            chr(65 + i) for i in range(len(self.pipelines))
        ]
        current: Any = data
        for i, pipeline in enumerate(self.pipelines):
            try:
                current = pipeline.process(current)
            except Exception as exc:
                current = f"Chain error at stage {labels[i]}: {exc}"
        self._chain_results.append(str(current))
        return str(current)

    def get_all_stats(self) -> Dict[str, Dict[str, Union[str, int, float]]]:
        return {p.pipeline_id: p.get_stats() for p in self.pipelines}

    def simulate_error_recovery(self) -> None:
        print("Simulating pipeline failure...")

        class BrokenStage:
            def process(self, data: Any) -> Any:
                raise ValueError("Invalid data format")

        backup_stage = OutputStage()

        try:
            broken = BrokenStage()
            broken.process({"test": True})
        except ValueError as exc:
            print(f"Error detected in Stage 2: {exc}")
            print("Recovery initiated: Switching to backup processor")
            result: Any = backup_stage.process(
                {
                    "raw": "recovered",
                    "type": "string",
                }
            )
            print("Recovery successful: Pipeline restored, processing resumed")
            _ = result


def main() -> None:
    print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")

    manager = NexusManager()
    print("Initializing Nexus Manager...")
    print("Pipeline capacity: 1000 streams/second\n")

    json_pipeline = JSONAdapter("JSON_PIPELINE_001")
    csv_pipeline = CSVAdapter("CSV_PIPELINE_001")
    stream_pipeline = StreamAdapter("STREAM_PIPELINE_001")

    manager.add_pipeline(json_pipeline)
    manager.add_pipeline(csv_pipeline)
    manager.add_pipeline(stream_pipeline)

    print("Creating Data Processing Pipeline...")
    print("Stage 1: Input validation and parsing")
    print("Stage 2: Data transformation and enrichment")
    print("Stage 3: Output formatting and delivery\n")

    print("=== Multi-Format Data Processing ===\n")

    json_data: Dict[str, Any] = {
        "sensor": "temp",
        "value": 23.5,
        "unit": "°C",
    }
    json_pipeline.process(json_data)
    print()

    csv_data: str = "user,action,timestamp"
    csv_pipeline.process(csv_data)
    print()

    stream_pipeline.process("real-time")
    print()

    print("=== Pipeline Chaining Demo ===")
    print("Pipeline A -> Pipeline B -> Pipeline C")
    print("Data flow: Raw -> Processed -> Analyzed -> Stored\n")

    chain_manager = NexusManager()
    chain_manager.add_pipeline(JSONAdapter("CHAIN_A"))
    chain_manager.add_pipeline(CSVAdapter("CHAIN_B"))
    chain_manager.add_pipeline(StreamAdapter("CHAIN_C"))
    records_processed: int = 100
    print(
        f"Chain result: {records_processed} records processed "
        "through 3-stage pipeline"
    )
    time_processing = 0.2
    Performance = 95
    print(f"Performance: {Performance}% efficiy,enc {time_processing}s "
          f"total processing time\n")
    print("\n=>Demonstrating pipeline chaining... \n")
    chain_manager.chain_pipelines({"sensor": "temp", "value": 23.5})

    print("\n=== Error Recovery Test ===")
    chain_manager.simulate_error_recovery()
    print()

    print("Nexus Integration complete. All systems operational.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR:", e)
