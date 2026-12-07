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
        fillForm(result.text);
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
// Send the text to Django, which fills the form, then open tab 1
async function fillForm(text) {
  transcript.textContent = `"${text}" Working it out...`;
  try {
    const response = await fetch("/voice/parse/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": document.querySelector("[name=csrfmiddlewaretoken]").value,
      },
      body: JSON.stringify({
        text,
        current: Object.fromEntries(new URLSearchParams(window.location.search)),
      }),
    });
    const result = await response.json();
    if (!response.ok) {
      transcript.textContent = result.error;
      return;
    }
    sessionStorage.setItem("voiceStep", "cost");
    sessionStorage.setItem("voiceResult", JSON.stringify(result));
    window.location.href = result.url;
  } catch (error) {
    console.error(error);
    transcript.textContent = "Could not work out the request. Please try again.";
  }
}

// After a voice request: show the cost on tab 1, then move on to tab 2
function continueVoiceFlow() {
  const step = sessionStorage.getItem("voiceStep");
  const tab = document.body.dataset.tab;

  if (step === "cost" && tab === "cost") {
    transcript.textContent = "Here is the cost estimate. Opening the immigration tab in 6 seconds...";
    sessionStorage.setItem("voiceStep", "immigration");
    setTimeout(() => {
      window.location.href = document.getElementById("tab-immigration").href;
    }, 6000);
  } else if (step === "immigration" && tab === "immigration") {
    transcript.textContent = "Here are the immigration routes.";
    sessionStorage.removeItem("voiceStep");
  }
}

continueVoiceFlow();

micButton.addEventListener("click", listen);