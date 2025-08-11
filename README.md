# API Fibonacci (FastAPI)

Esta pequeña API expone un endpoint para generar la secuencia de Fibonacci usando FastAPI.

## 1. Requisitos

- Python 3.10+ (recomendado)
- `pip`
- (Opcional) Postman o `curl` para hacer la petición

## 2. Clonar / Descargar el código

```bash
git clone <URL_DEL_REPO>
cd Alley-Run
```

## 3. Crear entorno virtual (opcional pero recomendado)

```bash
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
```

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 5. Ejecutar el servidor

Opción 1 (uvicorn directo):
```bash
uvicorn fibonacci.fibonacci:app --host 0.0.0.0 --port 8080 --reload
```

Opción 2 (función helper incluida):
```bash
python -c "from fibonacci.fibonacci import fastapi_entrypoint; fastapi_entrypoint()"
```

La API quedará disponible en: `http://localhost:8080`.

Documentación interactiva (Swagger UI):
```
http://localhost:8080/docs
```

## 6. Endpoint disponible

POST `/fibonacci`

Body (JSON):
```json
{
	"fibonacci_length": 10
}
```

Límites: `fibonacci_length` debe ser > 0 y <= 1000.

Respuesta ejemplo:
```json
{
	"total": 10,
	"sequence": [0,1,1,2,3,5,8,13,21,34]
}
```

Error ejemplo (longitud inválida):
```json
{
	"detail": [
		{
			"type": "value_error.number.not_le",
			"loc": ["body","fibonacci_length"],
			"msg": "Input should be less than or equal to 1000",
			"input": 5000
		}
	]
}
```

## 7. Probar con Postman

1. Abrir Postman.
2. Crear nueva petición tipo POST.
3. URL: `http://localhost:8080/fibonacci`
4. Pestaña Body -> raw -> seleccionar `JSON`.
5. Pegar el JSON del body:
```json
{
	"fibonacci_length": 15
}
```
6. Enviar y revisar la respuesta.

### Endpoints adicionales

- GET `/health` -> `{ "status": "ok" }`
- GET `/` -> información básica y rutas.

## 8. Probar con curl (alternativa)

```bash
curl -X POST http://localhost:8080/fibonacci \
	-H "Content-Type: application/json" \
	-d '{"fibonacci_length": 12}'
curl http://localhost:8080/health
```

## 9. Docker (opcional rápido)

Crear un `Dockerfile` (si aún no existe) con algo como:
```Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8080
CMD ["uvicorn", "fibonacci.fibonacci:app", "--host", "0.0.0.0", "--port", "8080"]
```

Build & run:
```bash
docker build -t fibonacci-api .
docker run -p 8080:8080 fibonacci-api
```

## 10. Despliegue en Cloud Run (resumen)

1. Autenticarse en gcloud: `gcloud auth login`
2. Definir proyecto: `gcloud config set project <PROJECT_ID>`
3. Construir imagen: `gcloud builds submit --tag gcr.io/<PROJECT_ID>/fibonacci-api` 
4. Deploy: `gcloud run deploy fibonacci-api --image gcr.io/<PROJECT_ID>/fibonacci-api --platform managed --allow-unauthenticated --region <REGION>`
5. Usar la URL resultante en Postman.

---

Listo. Con esto puedes ejecutar y probar la API localmente y también tienes una guía rápida para Docker y Cloud Run.

