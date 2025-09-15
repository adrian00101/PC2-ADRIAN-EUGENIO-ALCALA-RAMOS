#pregunta 2

tipos_mime = {
    ".gif":   "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".pdf":  "application/pdf",
    ".txt":  "text/plain",
    ".zip": "application/zip"
}
archivo = input("Nombre del archivo:").strip().lower()

for extension, mime in tipos_mime.items():
    if archivo.endswith(extension):
        print(mime)
        break
else:
    print("application/octet-stream")
