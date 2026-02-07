from fastapi import FastAPI, File, UploadFile
from fastapi.responses import StreamingResponse
from rembg import remove
from PIL import Image
import io

app = FastAPI()


@app.get("/health")
def health() :
    return {"status": "ok"}

@app.post("/remove-bg")
async def remove_bg(file: UploadFile = File(...)):
    Image_bytes = await file.read()
    image = Image.open(io.BytesIO(Image_bytes))

    output = remove(image)
    
    buffer = io.BytesIO() 
    output.save(buffer, format="PNG") # type: ignore
    buffer.seek(0)
    
    return StreamingResponse(buffer, media_type="image/png")

