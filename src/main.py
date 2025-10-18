# Minimal starter demo (Python)
from perception.detector import simple_camera_check
from sensors.simulated_sensor import SimulatedSensor
from llm.orchestrator import Orchestrator

def main():
    sim = SimulatedSensor()
    frame = sim.get_frame()
    eeg = sim.get_eeg()
    detections = simple_camera_check(frame)
    print("Simulated frame shape:", getattr(frame, "shape", None))
    print("Detections (sample):", detections)
    orch = Orchestrator()
    print(orch.safe_query("Summarize sensor status.", context={"detections": detections, "eeg_len": len(eeg)}))

if __name__ == "__main__":
    main()
