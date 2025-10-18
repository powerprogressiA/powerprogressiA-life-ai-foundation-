from sensors.simulated_sensor import SimulatedSensor
from perception.detector import simple_camera_check
from bio.preprocess import preprocess_eeg

def test_simulated_frame_and_detection():
    sim = SimulatedSensor()
    frame = sim.get_frame()
    assert frame is not None
    detections = simple_camera_check(frame)
    assert isinstance(detections, list)

def test_eeg_preprocess():
    sim = SimulatedSensor()
    eeg = sim.get_eeg()
    processed = preprocess_eeg(eeg)
    assert len(processed) == len(eeg)
