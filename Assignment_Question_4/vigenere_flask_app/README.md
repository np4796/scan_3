Setup Instructions
Follow these steps to set up and run the project locally:

1. Clone or Download the Project
Clone the repository or copy the project files into a local folder.

git clone <your-repo-url>
cd project/
Or manually download the files and navigate into the project folder.


2. Install Python
Ensure that Python 3.7 or higher is installed on your system.
You can verify by running:

python --version

3. Install Dependencies
Install required Python packages using the requirements.txt file:

pip install -r requirements.txt

4. Run the Flask App
Start the application by running:

python app.py
Once the server starts, open your browser and visit:
http://localhost:5000



How It Works
 Encryption
User uploads a .txt file.

A random key is generated.

A unique file ID (UUID) is generated.

The key and file ID are saved to keys.db.


Decryption
User uploads the encrypted file and inputs a key.

The app extracts the file ID and retrieves the correct key from SQLite.

If the user-provided key matches, it decrypts.

If not, decryption fails with an error message.