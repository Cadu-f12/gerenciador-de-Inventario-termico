from manager import Manager;
from file import File;
from sensor import Sensor;

menu_0: str = """[1] Registrar um sensor na lista
[2] Armazenar sensores
[3] Listar sensores
Digite um número ou -1 para sair: """;

registro_form: list[str] = [
    "Id: ",
    "Nome: ",
    "Local: "
];

#-----------------------------------------
sensors: list[Sensor] = [];
file: File = File("data.json");
manager: Manager = Manager(sensors, file);
user: int = 0;

while(user != -1):
    user = int(input(menu_0));
    print("-"*30);

    if(user == 1):
        id: int = int(input(registro_form[0]));
        nome: str = str(input(registro_form[1]));
        local: str = str(input(registro_form[2]));

        sensors.append(Sensor(id, nome, local));

        print("\nSensor registrado com sucesso!");
        print("-"*30);
    elif(user == 2):
        manager.store_sensors();

        print("\nSensores armazenados com sucesso!\n");
        print("-"*30);
    elif(user == 3):
        sensors_list: list[str] = manager.list_storage();

        for sensor in sensors_list:
            print(sensor);

        print("-"*30);
    else:
        if(user == -1):
            break;
        print("Opção inválida, tente novamente!");        


