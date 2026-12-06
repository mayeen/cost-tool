// Voice input: microphone -> Azure AI Speech -> text on the page
const micButton = document.getElementById("mic-button");
const transcript = document.getElementById("voice-transcript");

async function listen() {
  micButton.disabled = true;
  transcript.textContent = "Listening...";

  try {
    const response = await fetch("/voice/token/");
    const { token, region } = await response.json();

    const speechConfig = SpeechSDK.SpeechConfig.fromAuthorizationToken(token, region);
    speechConfig.speechRecognitionLanguage = "en-GB";
    const audioConfig = SpeechSDK.AudioConfig.fromDefaultMicrophoneInput();
    const recognizer = new SpeechSDK.SpeechRecognizer(speechConfig, audioConfig);

    // listens for one sentence and stops at the first pause
    recognizer.recognizeOnceAsync((result) => {
      if (result.reason === SpeechSDK.ResultReason.RecognizedSpeech) {
        transcript.textContent = result.text;
      } else {
        transcript.textContent = "Sorry, I did not catch that. Please try again.";
      }
      recognizer.close();
      micButton.disabled = false;
    });
   } catch (error) {
    console.error(error);
    transcript.textContent = "Voice is not available right now. " + error.message;
    micButton.disabled = false;
  }
}

micButton.addEventListener("click", listen);