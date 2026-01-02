import time
from config.settings import (
    INPUT_FILE_PATH,
    OUTPUT_FILE_PATH,
    POLL_INTERVAL_SECONDS,
)
from services.batch_service import (
    upload_input_file,
    create_batch_job,
    get_batch_status,
    download_output_file,
)
from services.file_service import ensure_output_dir

def main():
    print("🚀 Azure OpenAI Batch Processing Started")

    ensure_output_dir(OUTPUT_FILE_PATH)

    file_id = upload_input_file(INPUT_FILE_PATH)
    print(f"Input uploaded: {file_id}")

    batch_id = create_batch_job(file_id)
    print(f"Batch created: {batch_id}")

    while True:
        batch = get_batch_status(batch_id)
        print("Status:", batch.status)

        if batch.status in ("completed", "failed", "cancelled"):
            break

        time.sleep(POLL_INTERVAL_SECONDS)

    if batch.status == "completed":
        download_output_file(batch.output_file_id, OUTPUT_FILE_PATH)
        print("✅ Output downloaded")
    else:
        print("❌ Batch failed:", batch.status)

if __name__ == "__main__":
    main()
