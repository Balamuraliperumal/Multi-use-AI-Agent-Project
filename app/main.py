import subprocess
import threading
import time
from dotenv import load_dotenv
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

load_dotenv()

def run_backend():
    try:
        logger.info("starting Backend service...")
        subprocess.run(["uvicorn","app.backend.api:app","--host","127.0.0.1","--port","5000"],check=True)
    except CustomException as e:
        logger.error("Error with Backend service")
        raise CustomException("Failed to start Backend",e)
    
def run_frontend():
    try:
        logger.info("starting Frontend service...")
        subprocess.run(["streamlit","run","app/frontend/ui.py"],check=True)
    except CustomException as e:
        logger.error("Error with Frontend service")
        raise CustomException("Failed to start Frontend",e)

if __name__ == "__main__":
    try:
        backend_thread = threading.Thread(target=run_backend)
        backend_thread.start()
        time.sleep(2)
        run_frontend()
    except CustomException as e:
        logger.exception(f"CustomException occurred: {e}")
