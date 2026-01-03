from automation.utils.sensor_simulator import read_sensor

def test_temperature_range():
    data = read_sensor()
    assert 0 <= data["temperature"] <= 85
    
def test_voltage_value():
    assert read_sensor()["voltage"] == 3.3