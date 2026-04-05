from sensor import Sensor;
from file import File;

import json;

class Manager:
    def __init__(self, sensors: list[Sensor], file: File) -> None:
        self.sensors: list[Sensor] =  sensors;
        self.file: File = file;
    
    #Coloca todos os sensores da lista no arquivo
    def store_sensors(self) -> None:
        sensor_json: str;
        for sensors in self.sensors:
            sensor_json = json.dumps(sensors.__dict__);
            
            with open(self.file.path, "a") as arq:
                arq.write(sensor_json + "\n");

    #Pega todos os sensores json do arquivo
    def list_storage(self) -> list[str]:
        sensors_list: list[str];
        
        with open(self.file.path, "r") as arq:
            sensors_list = arq.readlines();
            
        i = 0
        for json_string in sensors_list:
            sensors_list[i] = json_string[:-1]
        
            i += 1;
        
        return sensors_list;