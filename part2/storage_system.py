import pymongo
import os
import random
import time
import uuid # Para generar IDs únicos si es necesario

class DistributedStorage:
    
    def __init__(self):
        # Lee las direcciones de los hosts desde las variables de entorno
        # Si no está en Docker, usa 'localhost' como default.
        host1 = os.environ.get('MONGO1_HOST', 'localhost')
        host2 = os.environ.get('MONGO2_HOST', 'localhost')
        
        port1 = 27017 # Puerto de mongo1 (default)
        port2 = int(os.environ.get('MONGO2_PORT', 27018)) # Puerto de mongo2

        print(f"Conectando a NODO_1 en: {host1}:{port1}")
        print(f"Conectando a NODO_2 en: {host2}:{port2 if host1 == 'localhost' else 27017}")

        try:
            # Si corres local sin Docker, mongo2 estará en 27018
            # Si corres en Docker, ambos están en 27017 internamente
            client1 = pymongo.MongoClient(f"mongodb://{host1}:{port1}/")
            client2 = pymongo.MongoClient(f"mongodb://{host2}:{port2 if host1 == 'localhost' else 27017}/")
            
            # Guardamos las *bases de datos* en una lista de nodos
            self.nodes = [
                client1['distributed_db'],
                client2['distributed_db']
            ]
            self.collection_name = 'documents'
            print("Conexión a MongoDB exitosa.")
        except Exception as e:
            print(f"Error conectando a MongoDB: {e}")
            self.nodes = []

    def _get_node_index(self, doc_id):
        # Usamos hash() para obtener un número del ID y % 2 para elegir nodo (0 o 1)
        return hash(str(doc_id)) % len(self.nodes)

    def insert_document(self, data):
        if not self.nodes:
            print("Error: No hay conexión a la BDD.")
            return

        # Aseguramos que el documento tenga un _id
        if '_id' not in data:
            data['_id'] = str(uuid.uuid4())
            
        doc_id = data['_id']
        
        # Obtenemos el índice del nodo
        node_index = self._get_node_index(doc_id)
        selected_node_db = self.nodes[node_index]
        
        try:
            # Insertamos en la colección 'documents' del nodo seleccionado
            collection = selected_node_db[self.collection_name]
            collection.insert_one(data)
            print(f"Documento {doc_id} insertado en NODO_{node_index}")
        except Exception as e:
            print(f"Error insertando documento: {e}")

    def find_document(self, document_id):
        if not self.nodes:
            print("Error: No hay conexión a la BDD.")
            return None

        print(f"\nBuscando documento '{document_id}' en todos los nodos...")
        
        for i, node_db in enumerate(self.nodes):
            collection = node_db[self.collection_name]
            document = collection.find_one({'_id': document_id})
            
            if document:
                print(f"Documento encontrado en NODO_{i}")
                return document
        
        print("Documento no encontrado.")
        return None

    def get_stats(self):
        if not self.nodes:
            print("Error: No hay conexión a la BDD.")
            return

        print("\n--- Estadísticas de Distribución ---")
        total_docs = 0
        for i, node_db in enumerate(self.nodes):
            try:
                count = node_db[self.collection_name].count_documents({})
                print(f"NODO_{i}: {count} documentos")
                total_docs += count
            except Exception as e:
                print(f"Error contando documentos en NODO_{i}: {e}")
        print(f"Total: {total_docs} documentos")


# Bloque principal para ejecutar el script
if __name__ == "__main__":
    # Esperar un momento para que los contenedores de Mongo inicien
    print("Esperando a que las BDD inicien ...")
    time.sleep(10) # Espera 10 segundos
    
    storage = DistributedStorage()
    
    if storage.nodes:
        # Generar e insertar 100 documentos
        print("\n--- Insertando 100 Documentos ---")
        doc_ids_to_find = []
        for i in range(100):
            doc_id = f"doc_id_{i}"
            if i % 10 == 0: # Guardamos algunos IDs para buscarlos luego
                doc_ids_to_find.append(doc_id)
                
            document = {
                '_id': doc_id,
                'data': f'Contenido aleatorio {random.randint(1, 1000)}',
                'timestamp': time.time()
            }
            storage.insert_document(document)
        
        # Mostrar estadísticas de distribución
        storage.get_stats()
        
        # Realizar búsquedas distribuidas
        for doc_id in doc_ids_to_find:
            storage.find_document(doc_id)
            
        # Prueba de búsqueda de un documento inexistente
        storage.find_document("doc_inexistente")