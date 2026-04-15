from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from model import predict_forgery
from preprocess import preprocess_image

app = FastAPI()

@app.post("/upload/")
async def upload_image(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = preprocess_image(contents)  # Preprocess the uploaded image
        result = predict_forgery(image)     # Predict forgery
        return JSONResponse(content={"result": result})
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)