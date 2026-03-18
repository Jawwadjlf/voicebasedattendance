# How to Set Up the Vosk Speech Recognition Model

For this bot to recognize speech offline, you need to download a pre-trained language model from the Vosk website.

We recommend using the small U.S. English model, which offers a good balance of performance and size.

## Steps

1.  **Download the Model**:
    Click this link to download the model zip file:
    [https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip](https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip)

2.  **Unzip the File**:
    After the download is complete, unzip the file. You will get a folder named `vosk-model-small-en-us-0.15`.

3.  **Place the Model Folder**:
    Move this entire folder into the main directory of the `attendance_bot` project. The `recognizer.py` script is already configured to look for the model in this specific location.

    Your project structure should look like this:

    ```
    attendance_bot/
    ├── vosk-model-small-en-us-0.15/
    │   ├── am/
    │   ├── conf/
    │   └── ... (other model files)
    ├── browser/
    ├── logs/
    ├── utils/
    ├── voice/
    ├── config.py
    ├── main.py
    └── requirements.txt
    └── ...
    ```

Once you have done this, the bot will be ready to use offline speech recognition.
