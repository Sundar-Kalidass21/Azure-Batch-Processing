from services.azure_client import get_azure_client
from config.settings import MODEL_DEPLOYMENT_NAME

client = get_azure_client()

def upload_input_file(file_path: str):
    with open(file_path, "rb") as f:
        file = client.files.create(
            file=f,
            purpose="batch"
        )
    return file.id

def create_batch_job(file_id: str):
    batch = client.batches.create(
        input_file_id=file_id,
        endpoint="/chat/completions",
        model=MODEL_DEPLOYMENT_NAME,
        completion_window="24h",
        metadata={"env": "poc"}
    )
    return batch.id

def get_batch_status(batch_id: str):
    return client.batches.retrieve(batch_id)

def download_output_file(output_file_id: str, output_path: str):
    content = client.files.content(output_file_id)
    with open(output_path, "wb") as f:
        f.write(content.read())
