import unittest
import requests

# 1. Función para obtener datos del controlador SDN (simulado con JSONPlaceholder)
def get_device_data(device_id):
    url = f"https://jsonplaceholder.typicode.com/users/{device_id}"
    response = requests.get(url)
    # Retorna el objeto JSON analizado como un diccionario de Python
    return response.json()

# 2. Clase de prueba unitaria que hereda de unittest.TestCase
class TestSDNMonitoring(unittest.TestCase):

    # PRUEBA 1: Validación de Tipo de Dato
    # Comprueba que la función devuelva un diccionario y no una lista o string.
    def test_tipo_dato(self):
        data = get_device_data(1)
        self.assertIsInstance(data, dict, "Error: Los datos recibidos no son un diccionario JSON.")

    # PRUEBA 2: Validación de Integridad de Atributos
    # Verifica que el objeto contenga claves esenciales para la gestión SDN.
    def test_integridad_atributos(self):
        data = get_device_data(1)
        # Verificamos que existan 'id' y 'username'
        self.assertIn('id', data, "Error: Falta la clave 'id' en los datos del dispositivo.")
        self.assertIn('username', data, "Error: Falta la clave 'username' en los datos del dispositivo.")

    # PRUEBA 3: Validación de Valor Esperado
    # Confirma que para el ID 1, el valor de 'id' sea exactamente 1.
    def test_valor_esperado(self):
        data = get_device_data(1)
        # Registro maestro: El ID solicitado debe ser el mismo que el ID recibido
        self.assertEqual(data['id'], 1, "Error: El ID del dispositivo no coincide con el registro maestro.")

if __name__ == '__main__':
    # Ejecuta el motor de pruebas de unittest
    unittest.main()
