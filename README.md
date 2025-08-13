## Descriere
Aplicatia este un microserviciu Python dezvoltat cu **FastAPI** pentru efectuarea celor 3 operatii matematice: 
	- **pow**, 
	- **fibonacci**
	- **factorial**
Arhitectura este una de tip **MVCS** (Models, Views, Controllers, Services), respectand principiile OOP. Include urmatoarele:
	- **controllers** = pentru endpoint-uri
	- **models** = modelul Pydantic
	- **services** = logica de calcul si integrare Kafka
	- **security** = autentificare JWT
	- **workers** = procesare asincrona
## Functionalitati:
	- autentificare bazata pe JWT cu o durata de viata de 30 de minute
	- cache cu SQLite pentru rezultate 
	- multithreading cu 5 fire de executie, ruland pe cate un thread separat
	- baza de date cu coloanele: id, operation, input, result
	- procesare asincrona cu Kafka
	- endpoint /health pentru statusul serviciilor. Se pot verifica statusul pentru: FastAPI, brokerul Kafka, consumatorul Kafka, baza de date SQLite si operatii matematice
	- validare input cu Pydantic
	- testare cu Pytest unde se verifica urmatoarele: cazurile de autentificare, rezultatul corect de calcul, enqueue Kafka si health.






