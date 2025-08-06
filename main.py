import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"

def add_device(data):
    """Agrega un nuevo dispositivo (POST)"""
    return requests.post(BASE_URL, json=data)

def list_devices():
    """Obtiene lista de dispositivos (GET)"""
    return requests.get(BASE_URL)

def update_device(device_id, data):
    """Actualiza información de un dispositivo (PUT)"""
    return requests.put(f"{BASE_URL}/{device_id}", json=data)

def delete_device(device_id):
    """Elimina un dispositivo (DELETE)"""
    return requests.delete(f"{BASE_URL}/{device_id}")

